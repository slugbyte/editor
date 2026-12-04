use std::borrow::Cow;
use std::path::Path;
use std::process::Command;

const MAJOR: &str = env!("CARGO_PKG_VERSION_MAJOR");
const MINOR: &str = env!("CARGO_PKG_VERSION_MINOR");
const PATCH: &str = env!("CARGO_PKG_VERSION_PATCH");

fn main() {
    let git_hash = Command::new("git")
        .args(["rev-parse", "HEAD"])
        .output()
        .ok()
        .filter(|output| output.status.success())
        .and_then(|x| String::from_utf8(x.stdout).ok())
        .or_else(|| option_env!("HELIX_NIX_BUILD_REV").map(|s| s.to_string()));

    // NOTE: (slugbyte) added build_date
    let build_date = Command::new("date")
        .args(["+%Y-%m-%d"])
        .output()
        .ok()
        .filter(|output| output.status.success())
        .and_then(|x| String::from_utf8(x.stdout).ok())
        .map(|x| x.trim().to_string());

    let minor = if MINOR.len() == 1 {
        // Print single-digit months in '0M' format
        format!("0{MINOR}")
    } else {
        MINOR.to_string()
    };
    let calver = if PATCH == "0" {
        format!("{MAJOR}.{minor}")
    } else {
        format!("{MAJOR}.{minor}.{PATCH}")
    };
    // NOTE: (slugbyte) builds made by `ii` (see ii.zon) carry their release stamp in II_* env
    // vars. Cargo only reruns this script when they change if we ask it to.
    for name in ["II_VERSION", "II_DESC", "II_DATE", "II_COMMIT", "II_DIRTY"] {
        println!("cargo:rerun-if-env-changed={name}");
    }
    let ii_stamp = std::env::var("II_VERSION").ok().map(|ii_version| {
        let ii_commit = std::env::var("II_COMMIT").unwrap_or_else(|_| "dev".to_string());
        let ii_commit_short: String = ii_commit.chars().take(8).collect();
        let ii_dirty = std::env::var("II_DIRTY").map(|dirty| dirty == "1").unwrap_or(false);
        let ii_dirty_mark = if ii_dirty { "-dirty" } else { "" };
        let ii_date = std::env::var("II_DATE").unwrap_or_else(|_| "dev".to_string());
        let ii_desc = std::env::var("II_DESC").unwrap_or_else(|_| "dev".to_string());
        format!("{ii_version} {ii_commit_short}{ii_dirty_mark} ({ii_date}) '{ii_desc}'")
    });

    let version: Cow<_> = match (&ii_stamp, &git_hash, &build_date) {
        (Some(ii_stamp), _, _) => ii_stamp.clone().into(),
        (None, Some(git_hash), Some(date)) => {
            format!("{} ({}) {} :)", calver, &git_hash[..8], date).into()
        }
        (None, Some(git_hash), None) => format!("{} ({})", calver, &git_hash[..8]).into(),
        _ => calver.into(),
    };

    println!(
        "cargo:rustc-env=BUILD_TARGET={}",
        std::env::var("TARGET").unwrap()
    );

    println!("cargo:rustc-env=VERSION_AND_GIT_HASH={}", version);

    if git_hash.is_none() {
        return;
    }

    // we need to revparse because the git dir could be anywhere if you are
    // using detached worktrees but there is no good way to obtain an OsString
    // from command output so for now we can't accept non-utf8 paths here
    // probably rare enough where it doesn't matter tough we could use gitoxide
    // here but that would be make it a hard dependency and slow compile times
    let Some(git_dir): Option<String> = Command::new("git")
        .args(["rev-parse", "--git-dir"])
        .output()
        .ok()
        .filter(|output| output.status.success())
        .and_then(|x| String::from_utf8(x.stdout).ok())
        .map(|x| x.trim().to_string())
    else {
        return;
    };
    // If heads starts pointing at something else (different branch)
    // we need to return
    let head = Path::new(&git_dir).join("HEAD");
    if head.exists() {
        println!("cargo:rerun-if-changed={}", head.display());
    }
    // if the thing head points to (branch) itself changes
    // we need to return
    let Some(head_ref): Option<String> = Command::new("git")
        .args(["symbolic-ref", "HEAD"])
        .output()
        .ok()
        .filter(|output| output.status.success())
        .and_then(|x| String::from_utf8(x.stdout).ok())
        .map(|x| x.trim().to_string())
    else {
        return;
    };
    let head_ref = Path::new(&git_dir).join(head_ref);
    if head_ref.exists() {
        println!("cargo:rerun-if-changed={}", head_ref.display());
    }
}
