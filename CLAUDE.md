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
- `slugbyte/MODS.md` current keymap table.
- Cheat sheet: edit `slugbyte/cheatsheet/build.py`, then `python3 slugbyte/cheatsheet/build.py`
  to re-render the PNGs.

## Build / test / install

- `cargo test -p helix-term --lib keymap`
- `cargo test -p helix-term --features integration --test integration`
- `cargo build --release && rm -f ~/.local/bin/e && /bin/cp target/release/e ~/.local/bin/e`
  (`cp` and `rm` are aliased away in the user's fish shell; there use `syscp` / `sysrm`, or
  `/bin/cp` / `/bin/rm`. Remove the old binary
  first: copying over it in place breaks its macOS code signature and it gets SIGKILLed).
- Grammars and queries load from the repo `runtime/` via the `~/.config/helix/runtime` symlink.
- Version control is git only (no jj).
