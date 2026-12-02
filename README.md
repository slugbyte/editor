# editor is a personal helix fork
> A rediculously fun personal helix fork (moving from workman to qwerty)

![A screenshot of helix with the lackluster theme](./screenshot.png)

## qwerty cheatsheet
![e qwerty keymap normal mode cheatsheet](./slugbyte/cheatsheet/cheatsheet-keyboard.png)
![e qwerty keymap menus alt and insert cheatsheet](./slugbyte/cheatsheet/cheatsheet-menus.png)

> regenerate with `python3 slugbyte/cheatsheet/build.py` after changing the keymap

## CONSTRUCTION
I'm still making tweeks so its not exactly stable yet.

## About
I made this for myself and it may not be for you. It's super opinionated, and changes some of the
default helix behavior. That said I think its rediculously fun and if you use the workman layout,
you may like it too. It pulls from ideas I have developed with a workman-layout neovim plugin I created
called [unruly-worker.nvim](https://github.com/slugbyte/unruly-worker.nvim). When I first switched
to helix I quickly found that lots of keymaps can not yet be configured without forking and directly
moding the codebase. Once I made a few key map mods, I got a little more adventurous and added a few
tweaks and features, and boom here we are. So far its been a really fun setup for me!


## Version
Tracks helix `master` (last synced 2026-11-30). The old workman fork is tagged `workman-final`.

## Installation
[You will need to build from source.](https://docs.helix-editor.com/building-from-source.html)

## Big Changes
> You can grep for "NOTE: (slugbyte)" to find comments where I made changes
* The keymap is being redesigned for qwerty (currently upstream defaults). The old workman keymap lives in `slugbyte/`.
* I added push_jump to lots of commands because I heavly use the jumplist.
* I added some custom commands (seen below).
* The default theme is my own `lackluser`, a delightful mostly monochrome colorscheme thats soft on the eyes.

## Custom Typed Commands
* `:wa` -> will set **status** to *a* random emote (to visually see that a a write has occured)
* `:rename` -> rename file in place
* `:trash or :delete` -> move file to $trash/trash_(date)_(origional_name)

#### Lil Changes
* I tweeked some gutter symbols
* I tweaked which styles were being used for borders, diagnostic messages, and more
* I added a function.call zig's highlight.scm which let me highlight fn declarations and calls seperatly (for zig)

###  FINDING CHANGES
grep for `NOTE: (slugbyte)`, and see [slugbyte/MODS.md](./slugbyte/MODS.md) for the full list.
