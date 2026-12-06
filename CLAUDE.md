# slugbyte's helix fork (binary `e`)

Personal helix fork on branch `qwerty` (upstream = helix-editor/helix). Fork changes are marked
`NOTE: (slugbyte)`; `slugbyte/MODS.md` is the list of every mod and the current keymap.

## Keep Zed in sync

Zed (helix mode) is set up to match this editor. **Any keymap or theme change made here must also
be applied to the Zed config, in the same change.**

- Keymap: `helix-term/src/keymap/default.rs` → `slugbyte/zed/keymap.json`.
  Find the equivalent Zed action (`vim::Helix*`, `vim::*`, `editor::*`, `pane::*`, `workspace::*`;
  Zed's defaults are in `assets/keymaps/vim.json` of zed-industries/zed at the installed version,
  `defaults read /Applications/Zed.app/Contents/Info CFBundleShortVersionString`). If Zed has no
  equivalent, list it in the header comment of `slugbyte/zed/keymap.json` instead of inventing one.
  Bindings sit in the `(vim_mode == helix_normal || vim_mode == helix_select) && !menu` context;
  null out Zed default prefixes (e.g. `z t`) that would make a single key wait.
- User config: `~/.config/helix/config.toml` `[keys]` overrides (e.g. `q` = `:wa`) are mirrored too,
  except `Q` (`:qa`): never bind anything in Zed that quits the app.
- Theme: `theme.toml` (lackluster) → run `python3 slugbyte/zed/build_theme.py` to regenerate
  `slugbyte/zed/lackluster.json`. New palette entries or scopes need a mapping in that script.
- Install: copy `slugbyte/zed/keymap.json` to `~/.config/zed/keymap.json` and
  `slugbyte/zed/lackluster.json` to `~/.config/zed/themes/lackluster.json` (Zed hot-reloads). Then
  check `~/Library/Logs/Zed/Zed.log` for keymap or theme errors.

## Also update with keymap changes

- `slugbyte_keymap` test in `helix-term/src/keymap.rs` (one case per fork binding).
- Integration tests that type the changed keys (`helix-term/tests/test/`).
- `runtime/tutor` lessons that teach the changed keys, and `helix-term/tests/test/tutor.rs`
  (one test per tutor exercise that depends on a fork binding). Tutor pages stay 22 lines tall.
- `slugbyte/MODS.md` current keymap table.
- Cheat sheet: edit `slugbyte/cheatsheet/build.py`, then `python3 slugbyte/cheatsheet/build.py`
  to re-render the PNGs.

## Build / test / install

- `cargo test -p helix-term --lib keymap`
- `cargo test -p helix-term --features integration --test integration`
- Dev builds are plain cargo: `cargo build --bin e` -> `target/debug/e`. `ii` only releases.
- Releases and installs go through `ii` (config in `ii.zon`, release log in `ii.re.zon`; see `ii --help`):
  - `ii e` -- show the last release and what is installed. Builds nothing.
  - `ii e --release --desc "text" --changelog "- bullets" [--minor | --major]` -- needs a clean
    tree; runs `cargo test --workspace`, commits `ii.re.zon` and a `CHANGELOG.md` entry, tags
    `e-v<version>`, installs `~/.local/bin/e`. Never pushes: `git push --follow-tags` to publish.
  - `ii e --install` -- install the release recorded in `ii.re.zon`, built from its tag.
  - `ii e --undo` / `ii e --history` -- roll back or list installed builds.
  - `e --version` shows the ii stamp (`II_*` env read in `helix-loader/build.rs`); a plain
    `cargo build` shows the calver + git hash instead.
- Grammars: `cargo run --release -- --grammar fetch && cargo run --release -- --grammar build`
  (cargo run sets `CARGO_MANIFEST_DIR`, so the repo `runtime/grammars` is used).
- Grammars and queries load from the repo `runtime/` via the `~/.config/helix/runtime` symlink:
  `mkdir -p ~/.config/helix && ln -sfn "$PWD/runtime" ~/.config/helix/runtime`.
