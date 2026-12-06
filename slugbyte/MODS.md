# slugbyte fork mods

Reference for every change this fork makes on top of upstream helix, so nothing gets lost
between upstream syncs or keymap rewrites. `grep -rn "NOTE: (slugbyte)"` finds them in code.

## Branches and history

| ref | what it is |
|---|---|
| `qwerty` | current fork: upstream `master` (2026-11-30, `ffcec2ede`) + the mods below, one commit per area |
| `workman-final` (tag) / `workman` | old fork: helix 25.07.1 + 17 custom commits, workman keymap. Frozen. |
| `upgrade-2026-03-18` | an earlier partial upgrade attempt (squashed, regressed `ui/editor.rs`). Superseded, safe to delete. |

Remote `upstream` = `https://github.com/helix-editor/helix.git`. To sync again later:

```sh
git fetch upstream && git rebase upstream/master   # on qwerty
```

## Mod status

| mod | origin commit(s) | status on `qwerty` |
|---|---|---|
| binary named `e`, `e --version` shows build date + `:)`, help header `e <ver>` | 6319fe13, 7c7cde2a | ported |
| `ii.zon` (release / install via `ii`, dev builds are plain `cargo build --bin e`, replaces the old `Makefile`), ii stamp in `e --version`, `editor.desktop` | 3dde314b, 7c7cde2a | reworked |
| push_jump on find/till char (`f t F T` and `<ret>` variant) | c8070514 | ported |
| push_jump on diag/change/ts-object/last-modification motions | c8070514 | **now upstream**, dropped |
| push_jump in jump_to_word only on valid label (TODO.md item) | — | **now upstream**, dropped |
| `unruly_normal_mode_or_keep_primary_selection` (esc in normal = keep primary) | 0a208784, a5f5dbea | ported, bound to `esc` |
| `:rename <name>` rename file in place | 8deb3100 | ported |
| `:trash` / `:delete` move file to `$trash/trash_helix_<date>__<name>` + close | 3185d523 | ported; falls back to `~/.Trash` on macOS if `$trash` unset |
| `:wa` sets status to a random emote | a5f5dbea | ported (uses `fastrand` instead of adding `rand`) |
| picker + preview borders styled with `ui.window` | 8aa6315d | ported |
| diagnostic popup + inline diagnostics use `diagnostic.{hint,info,warning,error}` | 8aa6315d | ported (upstream now uses `<sev>.diagnostic.inline`) |
| ascii gutter symbols: diag `!`, diff `+ - ~`, breakpoint `* ?`, paused `>` | 0a208784 | ported |
| comment query: `TODO NOTE DEBUG` are hint-level | 0a208784 | ported (merged with upstream's new tags) |
| zig query: calls are `@function.call` | 8aa6315d | ported |
| `theme.toml` = lackluster, `runtime/themes/lackluster.toml`, `helix_default_theme.toml` = original | 0a208784 et al | ported as-is |
| README, TODO.md, screenshot | various | ported |
| **workman keymap** (`keymap/default.rs`) | d64eced9 → a5f5dbea | **replaced** by the qwerty keymap below (upstream defaults + chosen workman habits). Old file kept at `slugbyte/workman-keymap.rs`, diff vs 25.07.1 at `slugbyte/workman-keymap.diff` |
| picker split keys: `C-h` = hsplit, `C-s` = vsplit (upstream `C-s` / `C-v`) | 0a208784 | reworked: picker `C-s` = vsplit, `C-v` = hsplit, matching the editor's split keys |
| `runtime/tutor` for this keymap: ch 1-13 fixed for fork keys, ch 14-17 added (navigation, files / pickers, syntax / LSP / git, power editing); `helix-term/tests/test/tutor.rs` types the fork-dependent exercises | f28bb1db6 + this | reworked |
| dev profile without debug-assertions (only in `upgrade-2026-03-18`, for highlight panic #13879) | 7c97bc0d | not ported; revisit if the panic shows up |

## Current qwerty keymap

Upstream helix defaults plus these changes (normal mode unless noted). Every one is checked by
the `slugbyte_keymap` test in `helix-term/src/keymap.rs`.

| keys | does | upstream had |
|---|---|---|
| `H` / `L` | extend to line begin (first non-blank) / line end; select mode: line start / end | unbound |
| `D` | delete without yanking | unbound |
| `c` / `C` | change without yanking / change and yank | `c` yanks, `A-c` no-yank, `C` copy to next line |
| `C-c` | toggle comments (`space c` too) | toggle comments (same as upstream) |
| `A-d` / `A-D` | copy selection to next / prev line | `C` / `A-C` |
| `A-r` | split selection on newlines | `A-s` |
| `A-X` | shrink selection to line bounds | `A-x` |
| `z` / `Z` | record / replay macro | view menu / sticky view menu |
| `q` / `Q` | unbound, free for config (`:wa` / `:qa`); no view menu | replay / record macro |
| `Y` | clipboard menu: `y` yank, `Y` yank main, `p`/`P` paste, `r` replace | unbound |
| `-` / `_` | prev / next diagnostic | unbound / trim selections |
| `A-=` | trim selections | `_` |
| `esc` | collapse to the primary selection (still exits other modes) | normal mode |
| `C-s` `C-v` `C-x` `C-o` | vsplit (side by side), hsplit (stacked), close, only. Same letters as the `C-w` menu, where `s` / `v` are swapped from upstream too and `x` also closes; pickers match | save selection / – / decrement / jump back |
| `C-h/j/k/l` | move to window left/down/up/right | unbound |
| `{` / `}` | jumplist back / forward | unbound |
| `space J` | save selection to jumplist | `C-s` |
| `tab` | flip selections | jump forward |
| `backspace` | remove primary selection | unbound |
| `'` | switch case (`~` too) | unbound |
| `@` / `$` / `#` | align view top / center / bottom (`V` top too) | select register / shell keep pipe / unbound |
| `C-y` / `C-p` | yank to clipboard (all selections, like `Y y`) / paste clipboard; insert `C-p` pastes at the cursor | unbound |
| `,` | repeat last motion | keep primary selection |
| `M` | match brackets (`mm` too) | unbound |
| `home` / `end` | file start / last line (select mode too) | line start / end |
| `G` | jump labels (goto_word) | goto line (use `:<n>`) |
| `R` | hover | replace with yanked |
| `A-p` | replace with yanked | select prev sibling (still on `A-left`) |
| `C-d` | goto definition | half page down |
| `C-r` | rename symbol | unbound |
| `V` | align view top | unbound |
| `C-f` | half page down; full pages on pagedown / pageup | full page down |
| `C-b` / `C-u` | unbound (`C-b` is the bottom dock in zed) | full / half page up |
| `C-i` | unbound (terminals send it as tab) | jump forward |
| `C-a` | unbound (no increment / decrement; `C-x` closes windows) | increment |
| insert `C-backspace` / `C-del` | delete word back / forward (`A-backspace` / `A-d` / `A-del` unbound) | unbound |

Trimmed from the upstream defaults (unbound on purpose, still reachable from the `space ?`
command palette; the `slugbyte_keymap` test checks they stay unbound):
`A-minus` `A-_` merge selections, `A-:` ensure forward, `A-X` shrink to line, `A-=` trim,
`A-(` `A-)` `S-tab` rotate / reverse contents, `A-i` `A-n` `A-a` `A-I` `A-e` `A-b` syntax moves
(kept on `A-up` / `A-down` / `A-left` / `A-right`), `A-u` `A-U` earlier / later, `?` reverse search,
`A-*` raw selection search, `C-esc` `C-backspace` `C-c` `C-ins` `S-ins` aliases, `C-a` increment,
`A-,` remove primary (use `backspace`), `A-.` / `A-;` aliases (use `,` / `tab`), `A-J` join with
space and `A-K` remove selections, and the `space G` debug menu.

Modifier layers: cmd = system, alt = application (rex panes: `alt+hjkl` focus, `alt+shift+hjkl`
move, `alt+s/v/x/o/z` split / close / only / zoom), ctrl = terminal / editor. So window keys are
ctrl only, and the editor must not bind `A-h/j/k/l`, `A-H/J/K/L`, `A-s/v/x/o/z` (rex eats them).

## Old workman keymap, by intent

Things the old keymap did on purpose that are worth keeping in mind for the qwerty one:

- **Movement on physical hjkl**: workman `y n e o` sit where qwerty `h j k l` are, so this maps straight across.
  `Y` / `O` extended to line start / end.
- **Window keys without the `C-w` prefix**: `C-h` hsplit, `C-s` vsplit, `C-x` close, `C-f` only,
  `C-y/n/e/o` jump to the window left/down/up/right (`C-w` submenu kept too, with `Y N E O` swap).
- **Jumplist on braces**: `{` back, `}` forward. push_jump added to lots of motions to make this useful.
- **Diagnostics on `-` / `_`** (prev / next), `R` hover, `C-d` goto definition, `C-r` rename symbol.
- **`f` / `F` = search next / prev**, `h` / `H` = find char, `t` / `T` = till char, `,` repeat motion.
- **`G` = goto_word** (jump labels).
- **Yank on `k`**, clipboard menu on `K` ("Kopy"), `C-k` yank main to clipboard, `A-k` yank to clipboard.
- **`d` = delete, `D` = delete no-yank; `c` = change no-yank, `C` = change (yank)**: defaults to not clobbering the register when changing.
- **`m` = match menu**, also holds surround and textobjects (`m a`, `m i`); `M` = match brackets.
- **`l` / `L` open line below / above**, `j` / `J` join.
- **`z` / `Z` record / replay macro.**
- **`esc` in normal mode collapses to the primary selection**, `C-esc` keep_selections, `backspace` remove primary, `C-backspace` remove others.
- **`'` switch case, `` ` `` lower, `"` upper.**
- **`C-j` file picker, `A-j` global search, `C-c` toggle comments, `C-m` save selection.**
- **`$` align menu (center/top/bottom), `V` align top, `#` sticky scroll menu, `|` shell menu.**
- **Insert mode**: `C-x` completion, `C-r` insert register, `C-u` / `C-k` kill to line start / end.

## Old workman keymap, full table

"same physical key on qwerty" is where your finger went on workman, translated to the qwerty letter
at that position. Many keys were mnemonic (d, c, w, b, u, p, i, g) rather than positional, so use
it as a hint, not a rule.

### Normal mode

| workman key | same physical key on qwerty | command | upstream qwerty default |
|---|---|---|---|
| `y / left` | `h / left` | move_char_left | `h / left` |
| `n / down` | `j / down` | move_visual_line_down | `j / down` |
| `e / up` | `k / up` | move_visual_line_up | `k / up` |
| `o / right` | `l / right` | move_char_right | `l / right` |
| `Y` | `H` | extend_to_first_nonwhitespace | — |
| `O` | `L` | extend_to_line_end | — |
| `pageup` | `pageup` | page_up | `C-b / pageup, z C-b / pageup, Z C-b / pageup` |
| `pagedown` | `pagedown` | page_down | `C-f / pagedown, z C-f / pagedown, Z C-f / pagedown` |
| `home` | `home` | goto_file_start | `g g` |
| `end` | `end` | goto_last_line | `g e` |
| `t` | `f` | find_till_char | `t` |
| `T` | `F` | till_prev_char | `T` |
| `h` | `d` | find_next_char | `f` |
| `H` | `D` | find_prev_char | `F` |
| `r` | `e` | replace | `r` |
| `,` | `,` | repeat_last_motion | `A-.` |
| `'` | `'` | switch_case | `~` |
| `\`` | `\`` | switch_to_lowercase | `\`` |
| `w` | `r` | move_next_word_start | `w` |
| `W` | `R` | move_next_long_word_start | `W` |
| `b` | `t` | move_prev_word_start | `b` |
| `B` | `T` | move_prev_long_word_start | `B` |
| `N` | `J` | move_next_word_end | `e` |
| `E` | `K` | move_next_long_word_end | `E` |
| `v` | `b` | select_mode | `v` |
| `G` | `G` | goto_word | `g w` |
| `g s` | `g s` | goto_file_start | `g g` |
| `g e` | `g k` | goto_last_line | `g e` |
| `g \|` | `g \|` | goto_column | `g \|` |
| `g f` | `g u` | goto_file | `g f` |
| `g y` | `g h` | goto_first_nonwhitespace | `g s` |
| `g Y` | `g H` | goto_line_start | `home, g h` |
| `g o` | `g l` | goto_line_end | `end, g l` |
| `g d` | `g w` | goto_definition | `g d` |
| `g D` | `g W` | goto_declaration | `g D` |
| `g t` | `g f` | goto_type_definition | `g y` |
| `g r` | `g e` | goto_reference | `g r` |
| `g R` | `g E` | select_references_to_symbol_under_cursor | `space h` |
| `g i` | `g ;` | goto_implementation | `g i` |
| `g l` | `g m` | goto_last_accessed_file | `g a` |
| `g m` | `g c` | goto_last_modified_file | `g m` |
| `g n` | `g j` | goto_next_buffer | `g n` |
| `g p` | `g o` | goto_previous_buffer | `g p` |
| `g .` | `g .` | goto_last_modification | `g .` |
| `g w` | `g r` | goto_word | `g w` |
| `:` | `:` | command_mode | `:` |
| `i` | `;` | insert_mode | `i` |
| `I` | `:` | insert_at_line_start | `I` |
| `a` | `a` | append_mode | `a` |
| `A` | `A` | insert_at_line_end | `A` |
| `l` | `m` | open_below | `o` |
| `L` | `M` | open_above | `O` |
| `d` | `w` | delete_selection | `d` |
| `D` | `W` | delete_selection_noyank | `A-d` |
| `c` | `v` | change_selection_noyank | `A-c` |
| `C` | `V` | change_selection | `c` |
| `A-c` | `A-v` | copy_selection_on_next_line | `C` |
| `s` | `s` | select_regex | `s` |
| `A-s` | `A-s` | split_selection_on_newline | `A-s` |
| `S` | `S` | split_selection | `S` |
| `;` | `p` | collapse_selection | `;` |
| `tab` | `tab` | flip_selections | `A-;` |
| `S-tab` | `S-tab` | reverse_selection_contents | — |
| `%` | `%` | select_all | `%` |
| `x` | `x` | extend_line_below | `x` |
| `X` | `X` | extend_to_line_bounds | `X` |
| `M` | `C` | match_brackets | `m m` |
| `m m` | `c c` | match_brackets | `m m` |
| `m s` | `c s` | surround_add | `m s` |
| `m r` | `c e` | surround_replace | `m r` |
| `m d` | `c w` | surround_delete | `m d` |
| `m a` | `c a` | select_textobject_around | `m a` |
| `m i` | `c ;` | select_textobject_inner | `m i` |
| `[ d` | `[ w` | goto_prev_diag | `[ d` |
| `[ D` | `[ W` | goto_first_diag | `[ D` |
| `[ g` | `[ g` | goto_prev_change | `[ g` |
| `[ G` | `[ G` | goto_first_change | `[ G` |
| `[ f` | `[ u` | goto_prev_function | `[ f` |
| `[ t` | `[ f` | goto_prev_class | `[ t` |
| `[ a` | `[ a` | goto_prev_parameter | `[ a` |
| `[ c` | `[ v` | goto_prev_comment | `[ c` |
| `[ e` | `[ k` | goto_prev_entry | `[ e` |
| `[ T` | `[ F` | goto_prev_test | `[ T` |
| `[ p` | `[ o` | goto_prev_paragraph | `[ p` |
| `[ space` | `[ space` | add_newline_above | `[ space` |
| `] d` | `] w` | goto_next_diag | `] d` |
| `] D` | `] W` | goto_last_diag | `] D` |
| `] g` | `] g` | goto_next_change | `] g` |
| `] G` | `] G` | goto_last_change | `] G` |
| `] f` | `] u` | goto_next_function | `] f` |
| `] t` | `] f` | goto_next_class | `] t` |
| `] a` | `] a` | goto_next_parameter | `] a` |
| `] c` | `] v` | goto_next_comment | `] c` |
| `] e` | `] k` | goto_next_entry | `] e` |
| `] T` | `] F` | goto_next_test | `] T` |
| `] p` | `] o` | goto_next_paragraph | `] p` |
| `] space` | `] space` | add_newline_below | `] space` |
| `/` | `/` | search | `/, z /, Z /` |
| `?` | `?` | rsearch | `?, z ?, Z ?` |
| `f` | `u` | search_next | `n, z n, Z n` |
| `F` | `U` | search_prev | `N, z N, Z N` |
| `*` | `*` | search_selection_detect_word_boundaries | `*` |
| `u` | `i` | undo | `u` |
| `U` | `I` | redo | `U` |
| `k` | `n` | yank | `y` |
| `p` | `o` | paste_after | `p` |
| `P` | `O` | paste_before | `P` |
| `A-p` | `A-o` | replace_with_yanked | `R` |
| `C-p` | `C-o` | paste_clipboard_after | `space p` |
| `z` | `z` | record_macro | `Q` |
| `Z` | `Z` | replay_macro | `q` |
| `>` | `>` | indent | `>` |
| `<` | `<` | unindent | `<` |
| `=` | `=` | format_selections | `=` |
| `j` | `y` | join_selections | `J` |
| `J` | `Y` | join_selections_space | `A-J` |
| `esc` | `esc` | unruly_normal_mode_or_keep_primary_selection | — |
| `C-esc` | `C-esc` | keep_selections | `K` |
| `backspace` | `backspace` | remove_primary_selection | `A-,` |
| `C-backspace` | `C-backspace` | remove_selections | `A-K` |
| `&` | `&` | align_selections | `&` |
| `_` | `_` | goto_next_diag | `] d` |
| `-` | `-` | goto_prev_diag | `[ d` |
| `R` | `E` | hover | `space k` |
| `(` | `(` | rotate_selections_backward | `(` |
| `)` | `)` | rotate_selections_forward | `)` |
| `C-d` | `C-w` | goto_definition | `g d` |
| `C-r` | `C-e` | rename_symbol | `space r` |
| `C-m` | `C-c` | save_selection | `C-s` |
| `C-j` | `C-y` | file_picker | `space f` |
| `A-j` | `A-y` | global_search | `space /` |
| `C-w C-w / w` | `C-r C-r / r` | rotate_view | `C-w C-w / w, space w C-w / w` |
| `C-w C-t / t` | `C-r C-f / f` | transpose_view | `C-w C-t / t, space w C-t / t` |
| `C-w C-h / h` | `C-r C-d / d` | hsplit | `C-w C-s / s, space w C-s / s` |
| `C-w C-s / s` | `C-r C-s / s` | vsplit | `C-w C-v / v, space w C-v / v` |
| `C-w C-x / x` | `C-r C-x / x` | wclose | `C-w C-q / q, space w C-q / q` |
| `C-w C-f / f` | `C-r C-u / u` | wonly | `C-w C-o / o, space w C-o / o` |
| `C-w C-y / y / left` | `C-r C-h / h / left` | jump_view_left | `C-w C-h / h / left, space w C-h / h / left` |
| `C-w C-n / n / down` | `C-r C-j / j / down` | jump_view_down | `C-w C-j / j / down, space w C-j / j / down` |
| `C-w C-e / e / up` | `C-r C-k / k / up` | jump_view_up | `C-w C-k / k / up, space w C-k / k / up` |
| `C-w C-o / o / right` | `C-r C-l / l / right` | jump_view_right | `C-w C-l / l / right, space w C-l / l / right` |
| `C-w Y` | `C-r H` | swap_view_left | `C-w H, space w H` |
| `C-w N` | `C-r J` | swap_view_down | `C-w J, space w J` |
| `C-w E` | `C-r K` | swap_view_up | `C-w K, space w K` |
| `C-w O` | `C-r L` | swap_view_right | `C-w L, space w L` |
| `C-h` | `C-d` | hsplit | `C-w C-s / s, space w C-s / s` |
| `C-s` | `C-s` | vsplit | `C-w C-v / v, space w C-v / v` |
| `C-x` | `C-x` | wclose | `C-w C-q / q, space w C-q / q` |
| `C-f` | `C-u` | wonly | `C-w C-o / o, space w C-o / o` |
| `C-y` | `C-h` | jump_view_left | `C-w C-h / h / left, space w C-h / h / left` |
| `C-n` | `C-j` | jump_view_down | `C-w C-j / j / down, space w C-j / j / down` |
| `C-e` | `C-k` | jump_view_up | `C-w C-k / k / up, space w C-k / k / up` |
| `C-o` | `C-l` | jump_view_right | `C-w C-l / l / right, space w C-l / l / right` |
| `C-c` | `C-v` | toggle_comments | `C-c, space c` |
| `}` | `}` | jump_forward | `C-i / tab` |
| `{` | `{` | jump_backward | `C-o` |
| `space f` | `space u` | file_picker | `space f` |
| `space F` | `space U` | file_picker_in_current_directory | `space F` |
| `space e` | `space k` | file_explorer | `space e` |
| `space E` | `space K` | file_explorer_in_current_buffer_directory | `space .` |
| `space b` | `space t` | buffer_picker | `space b` |
| `space j` | `space y` | jumplist_picker | `space j` |
| `space s` | `space s` | symbol_picker | — |
| `space S` | `space S` | workspace_symbol_picker | — |
| `space d` | `space w` | diagnostics_picker | `space d` |
| `space D` | `space W` | workspace_diagnostics_picker | `space D` |
| `space a` | `space a` | code_action | `space a` |
| `space l` | `space m` | last_picker | `space '` |
| `space G l` | `space G m` | dap_launch | `space G l` |
| `space G r` | `space G e` | dap_restart | `space G r` |
| `space G b` | `space G t` | dap_toggle_breakpoint | `space G b` |
| `space G c` | `space G v` | dap_continue | `space G c` |
| `space G h` | `space G d` | dap_pause | `space G h` |
| `space G i` | `space G ;` | dap_step_in | `space G i` |
| `space G o` | `space G l` | dap_step_out | `space G o` |
| `space G n` | `space G j` | dap_next | `space G n` |
| `space G v` | `space G b` | dap_variables | `space G v` |
| `space G t` | `space G f` | dap_terminate | `space G t` |
| `space G C-c` | `space G C-v` | dap_edit_condition | `space G C-c` |
| `space G C-l` | `space G C-m` | dap_edit_log | `space G C-l` |
| `space G s t` | `space G s f` | dap_switch_thread | `space G s t` |
| `space G s f` | `space G s u` | dap_switch_stack_frame | `space G s f` |
| `space G e` | `space G k` | dap_enable_exceptions | `space G e` |
| `space G E` | `space G K` | dap_disable_exceptions | `space G E` |
| `space /` | `space /` | global_search | `space /` |
| `space ?` | `space ?` | command_palette | `space ?` |
| `A-k` | `A-n` | yank_to_clipboard | `space y` |
| `C-k` | `C-n` | yank_main_selection_to_clipboard | `space Y` |
| `C-ins` | `C-ins` | yank_main_selection_to_clipboard | `space Y` |
| `S-ins` | `S-ins` | paste_clipboard_after | `space p` |
| `K K` | `N N` | yank_main_selection_to_clipboard | `space Y` |
| `K k` | `N n` | yank_to_clipboard | `space y` |
| `K p` | `N o` | paste_clipboard_after | `space p` |
| `K P` | `N O` | paste_clipboard_before | `space P` |
| `K d` | `N w` | delete_selection_noyank | `A-d` |
| `K c` | `N v` | change_selection_noyank | `A-c` |
| `K r` | `N e` | replace_selections_with_clipboard | `space R` |
| `V` | `B` | align_view_top | `z t, Z t` |
| `$ $ / c / m` | `$ $ / v / c` | align_view_center | `z z / c, Z z / c` |
| `$ @ / t` | `$ @ / f` | align_view_top | `z t, Z t` |
| `$ # / b` | `$ # / t` | align_view_bottom | `z b, Z b` |
| `# e / up` | `# k / up` | scroll_up | `z k / up, Z k / up` |
| `# n / down` | `# j / down` | scroll_down | `z j / down, Z j / down` |
| `# E` | `# K` | page_cursor_half_up | `C-u, z C-u / backspace, Z C-u / backspace` |
| `# N` | `# J` | page_cursor_half_down | `C-d, z C-d / space, Z C-d / space` |
| `\| p` | `\| o` | shell_pipe | `\|` |
| `\| P` | `\| O` | shell_pipe_to | `A-\|` |
| `\| i` | `\| ;` | shell_insert_output | `!` |
| `\| a` | `\| a` | shell_append_output | `A-!` |
| `\| k` | `\| n` | shell_keep_pipe | `$` |
| `@` | `@` | select_register | — |
| `C-z` | `C-z` | suspend | `C-z` |

### Select mode

| workman key | same physical key on qwerty | command | upstream qwerty default |
|---|---|---|---|
| `y / left` | `h / left` | extend_char_left | `h / left` |
| `n / down` | `j / down` | extend_visual_line_down | `j / down` |
| `e / up` | `k / up` | extend_visual_line_up | `k / up` |
| `o / right` | `l / right` | extend_char_right | `l / right` |
| `w` | `r` | extend_next_word_start | `w` |
| `W` | `R` | extend_next_long_word_start | `W` |
| `b` | `t` | extend_prev_word_start | `b` |
| `B` | `T` | extend_prev_long_word_start | `B` |
| `N` | `J` | extend_next_word_end | `e` |
| `E` | `K` | extend_next_long_word_end | `E` |
| `f` | `u` | extend_search_next | `n` |
| `F` | `U` | extend_search_prev | `N` |
| `t` | `f` | extend_till_char | `t` |
| `T` | `F` | extend_till_prev_char | `T` |
| `h` | `d` | extend_next_char | `f` |
| `H` | `D` | extend_prev_char | `F` |
| `Y` | `H` | extend_to_line_start | `home` |
| `O` | `L` | extend_to_line_end | `end` |
| `esc` | `esc` | exit_select_mode | `esc` |
| `v` | `b` | normal_mode | `v` |
| `g s` | `g s` | extend_to_file_start | `g g` |
| `g e` | `g k` | extend_to_last_line | `g e` |
| `g \|` | `g \|` | extend_to_column | `g \|` |
| `g N` | `g J` | extend_line_up | `g k` |
| `g E` | `g K` | extend_line_down | `g j` |
| `g w` | `g r` | extend_to_word | `g w` |

### Insert mode

| workman key | same physical key on qwerty | command | upstream qwerty default |
|---|---|---|---|
| `esc` | `esc` | normal_mode | `esc` |
| `C-x` | `C-x` | completion | `C-x` |
| `C-r` | `C-e` | insert_register | `C-r` |
| `C-backspace` | `C-backspace` | delete_word_backward | `C-w / A-backspace` |
| `C-del` | `C-del` | delete_word_forward | `A-d / A-del` |
| `C-u` | `C-i` | kill_to_line_start | `C-u` |
| `C-k` | `C-n` | kill_to_line_end | `C-k` |
| `backspace / S-backspace` | `backspace / S-backspace` | delete_char_backward | `C-h / backspace / S-backspace` |
| `del` | `del` | delete_char_forward | `C-d / del` |
| `ret` | `ret` | insert_newline | `C-j / ret` |
| `tab` | `tab` | smart_tab | `tab` |
| `S-tab` | `S-tab` | insert_tab | `S-tab` |
| `up` | `up` | move_visual_line_up | `up` |
| `down` | `down` | move_visual_line_down | `down` |
| `left` | `left` | move_char_left | `left` |
| `right` | `right` | move_char_right | `right` |
| `pageup` | `pageup` | page_up | `pageup` |
| `pagedown` | `pagedown` | page_down | `pagedown` |
| `home` | `home` | goto_line_start | `home` |
| `end` | `end` | goto_line_end_newline | `end` |
