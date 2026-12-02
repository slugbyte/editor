#!/usr/bin/env python3
"""Build the qwerty cheat sheet images.

Edit the KEYS / MENUS tables below, then run:  python3 slugbyte/cheatsheet/build.py
Writes keyboard.html + menus.html next to this file and renders them to
slugbyte/cheatsheet/cheatsheet-*.png with headless Chrome.
"""

import html
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# key: (shift glyph, shift label, plain glyph, plain label, ctrl label, space label)
# a label of "" leaves that band empty. "C-x" and "␣x" prefixes are added automatically.
KEYS = {
    "1": ("!", "shell insert output", "1", "", "", ""),
    "2": ("@", "select register", "2", "", "", ""),
    "3": ("#", "", "3", "", "", ""),
    "4": ("$", "shell keep pipe", "4", "", "", ""),
    "5": ("%", "select all", "5", "", "", ""),
    "6": ("^", "", "6", "", "", ""),
    "7": ("&", "align selections", "7", "", "", ""),
    "8": ("*", "search selection", "8", "", "", ""),
    "9": ("(", "rotate sel prev", "9", "", "", ""),
    "0": (")", "rotate sel next", "0", "", "", ""),
    "q": ("Q", "view menu sticky", "q", "view menu", "close split", ""),
    "w": ("W", "WORD next", "w", "word next", "window menu", "window menu"),
    "e": ("E", "WORD end", "e", "word end", "", "file explorer"),
    "r": ("R", "lsp hover", "r", "replace char", "lsp rename", "lsp rename"),
    "t": ("T", "till prev char", "t", "till next char", "", ""),
    "y": ("Y", "clipboard menu", "y", "yank", "", "yank to clipboard"),
    "u": ("U", "redo", "u", "undo", "half page up", ""),
    "i": ("I", "insert line start", "i", "insert", "", ""),
    "o": ("O", "open line above", "o", "open line below", "only split", ""),
    "p": ("P", "paste before", "p", "paste after", "paste clipboard", "paste clipboard"),
    "[": ("{", "jumplist back", "[", "prev … menu", "", ""),
    "]": ("}", "jumplist next", "]", "next … menu", "", ""),
    "a": ("A", "append line end", "a", "append", "increment", "code action"),
    "s": ("S", "split on regex", "s", "select regex", "horizontal split", "symbol picker"),
    "d": ("D", "delete no yank", "d", "delete", "goto definition", "diagnostics"),
    "f": ("F", "find prev char", "f", "find next char", "half page down", "file picker"),
    "g": ("G", "jump labels", "g", "goto menu", "", "changed files"),
    "h": ("H", "to line begin", "h", "←", "focus left", "select references"),
    "j": ("J", "join lines", "j", "↓", "focus down", "jumplist picker"),
    "k": ("K", "keep matching", "k", "↑", "focus up", "lsp hover"),
    "l": ("L", "to line end", "l", "→", "focus right", ""),
    ";": (":", "command line", ";", "collapse selection", "", ""),
    "'": ("\"", "select register", "'", "toggle case", "", "last picker"),
    "z": ("Z", "macro replay", "z", "macro record", "suspend", ""),
    "x": ("X", "extend to line", "x", "select line", "decrement", ""),
    "c": ("C", "change + yank", "c", "change", "comment toggle", "comment toggle"),
    "v": ("V", "align view top", "v", "select mode", "vertical split", ""),
    "b": ("B", "WORD prev", "b", "word prev", "half page up", "buffer picker"),
    "n": ("N", "search prev", "n", "search next", "", ""),
    "m": ("M", "match bracket", "m", "match menu", "", ""),
    ",": ("<", "unindent", ",", "repeat motion", "", ""),
    ".": (">", "indent", ".", "repeat insert", "", "explore buffer dir"),
    "/": ("?", "search above", "/", "search below", "", "global search"),
    "`": ("~", "toggle case", "`", "lowercase", "", ""),
    "\\": ("|", "shell pipe", "\\", "", "", ""),
    "=": ("+", "", "=", "format", "", ""),
    "-": ("_", "next diagnostic", "-", "prev diagnostic", "", ""),
}

ROWS = [
    list("1234567890"),
    list("qwertyuiop[]"),
    list("asdfghjkl;'"),
    list("zxcvbnm,./"),
]
EXTRA = list("`\\=-")  # bottom-right column, like the nvim sheets

SPECIAL = [
    ("esc", "keep primary selection", "C-esc keep matching"),
    ("tab", "flip selections", "S-tab reverse contents"),
    ("backspace", "drop primary selection", "C-backspace drop others"),
    ("home / end", "file start / last line", "pageup / pagedown full page"),
]

MENUS = [
    ("g", "goto", [
        ("g", "file start"), ("e", "last line"), ("h / l", "line start / end"),
        ("s", "first non-blank"), ("d / D", "definition / declaration"),
        ("y", "type definition"), ("r", "references"), ("i", "implementation"),
        ("t c b", "window top / center / bottom"), ("a", "last accessed file"),
        ("m", "last modified file"), ("n / p", "next / prev buffer"),
        ("j / k", "move line down / up"), (".", "last modification"),
        ("w", "jump labels"), ("f", "file under cursor"), ("|", "column"),
    ]),
    ("m", "match", [
        ("m", "matching bracket"), ("s", "surround add"), ("r", "surround replace"),
        ("d", "surround delete"), ("a", "select around object"), ("i", "select inside object"),
    ]),
    ("[ / ]", "prev / next", [
        ("d / D", "diagnostic / first-last"), ("g / G", "change / first-last"),
        ("f", "function"), ("t", "class"), ("a", "parameter"), ("c", "comment"),
        ("e", "entry"), ("T", "test"), ("p", "paragraph"), ("x", "xml element"),
        ("space", "add blank line"),
    ]),
    ("Y", "clipboard", [
        ("y", "yank selections"), ("Y", "yank main selection"),
        ("p / P", "paste after / before"), ("r", "replace with clipboard"),
    ]),
    ("q / Q", "view (Q sticky)", [
        ("q c", "center cursor"), ("t / b", "cursor to top / bottom"), ("m", "middle"),
        ("j / k", "scroll down / up"), ("C-f / C-b", "half page down / up"),
        ("/ ? n N", "search"),
    ]),
    ("C-w / ␣w", "window", [
        ("h j k l", "focus"), ("H J K L", "swap"), ("s / v", "horizontal / vertical split"),
        ("q", "close"), ("o", "only"), ("w", "rotate"), ("t", "transpose"),
        ("f / F", "file under cursor in split"), ("n s / n v", "new scratch split"),
    ]),
    ("␣", "space leader", [
        ("f / F", "files / in cwd"), ("e / .", "explorer / buffer dir"), ("b", "buffers"),
        ("j / J", "jumplist / save to jumplist"), ("s / S", "symbols / workspace"),
        ("d / D", "diagnostics / workspace"), ("g", "changed files"), ("'", "last picker"),
        ("/", "global search"), ("a", "code action"), ("r", "rename"), ("k", "hover"),
        ("h", "select references"), ("c / C", "line / block comment"),
        ("y Y p P R", "clipboard"), ("G", "debug menu"), ("?", "command palette"),
    ]),
    ("A-", "alt", [
        ("A-.", "repeat motion"), ("A-c / A-C", "copy sel next / prev line"),
        ("A-d", "delete no yank"), ("A-p", "replace with yanked"),
        ("A-o / A-i", "expand / shrink (syntax)"), ("A-n / A-left", "next / prev sibling"),
        ("A-a / A-I", "all siblings / children"), ("A-e / A-b", "parent end / start"),
        ("A-s", "split on newline"), ("A-x", "shrink to line"), ("A-=", "trim selections"),
        ("A-; ", "flip selections"), ("A-, / A-K", "drop primary / matching"),
        ("A-j", "global search"), ("A-u / A-U", "earlier / later"),
        ("A-` ", "uppercase"), ("A-J", "join with space"), ("A-*", "search selection raw"),
    ]),
    ("insert", "insert mode", [
        ("esc", "normal mode"), ("C-x", "completion"), ("C-r", "insert register"),
        ("C-w / C-bksp", "delete word back"), ("A-d / C-del", "delete word forward"),
        ("C-u / C-k", "kill to line start / end"), ("C-s", "undo checkpoint"),
    ]),
]

CSS = """
:root {
  --page: #e9ebe1;
  --b1: #c9d0ac;   /* shift band */
  --b2: #a9ae95;   /* plain band */
  --b3: #7f8571;   /* ctrl band */
  --b4: #676c5b;   /* space-leader band */
  --ink: #1c1e17;
  --ink-soft: #3f4236;
  --light: #f4f6ea;
  --prefix: #cdd8a4;
  --special: #8e8f88;
  --rule: #565a4b;
  --mono: "Roboto Mono", ui-monospace, Menlo, monospace;
  --sans: "Roboto", "Helvetica Neue", Arial, sans-serif;
  color-scheme: light;
}
* { box-sizing: border-box; }
html, body { margin: 0; background: var(--page); color: var(--ink); font-family: var(--sans); }
.sheet { width: 2000px; padding: 20px; display: flex; flex-direction: column; gap: 10px; }
.head { display: flex; align-items: baseline; justify-content: space-between; padding: 0 4px 6px; }
.head h1 { margin: 0; font-size: 34px; font-weight: 700; letter-spacing: .01em; }
.head .legend { display: flex; gap: 18px; font-size: 18px; color: var(--ink-soft); }
.chip { display: inline-block; padding: 2px 10px; border-radius: 6px; font-weight: 600; }
.chip.s { background: var(--b1); } .chip.p { background: var(--b2); }
.chip.c { background: var(--b3); color: var(--light); } .chip.l { background: var(--b4); color: var(--light); }
.row { display: flex; gap: 12px; }
.key { width: 150px; border-radius: 8px; overflow: hidden; display: flex; flex-direction: column; flex: none;
       box-shadow: 0 1px 0 var(--rule); }
.band { height: 64px; display: flex; align-items: center; justify-content: space-between; gap: 6px; padding: 0 10px; }
.band + .band { border-top: 2px solid rgba(28,30,23,.18); }
.band.s { background: var(--b1); } .band.p { background: var(--b2); }
.band.c { background: var(--b3); color: var(--light); } .band.l { background: var(--b4); color: var(--light); }
.g { font-size: 30px; font-weight: 700; min-width: 22px; white-space: nowrap; flex: none; }
.band.c .g, .band.l .g { font-size: 20px; font-weight: 500; color: var(--prefix); font-family: var(--mono); }
.t { font-size: 18px; line-height: 1.12; text-align: right; }
.band.c .t, .band.l .t { font-weight: 600; }
.t.arrow { font-size: 40px; line-height: 1; flex: 1; text-align: center; }
.band.empty .g { opacity: .55; }
.wide { width: 312px; }
.cap { border-radius: 70px 8px 8px 8px; background: var(--special); color: var(--ink); display: flex;
       flex-direction: column; justify-content: center; align-items: flex-end; padding: 0 22px; gap: 8px; }
.cap b { font-size: 36px; font-weight: 500; letter-spacing: .02em; }
.cap span { font-size: 18px; text-align: right; }
.cap small { font-size: 16px; color: #2c2e27; text-align: right; }
.spacer { width: 150px; flex: none; }
/* menus sheet */
.menus { columns: 4; column-gap: 14px; }
.menus .menu { break-inside: avoid; margin-bottom: 14px; }
.menu { background: var(--b2); border-radius: 8px; overflow: hidden; }
.menu h2 { margin: 0; background: var(--b4); color: var(--light); font-size: 22px; font-weight: 600;
           padding: 10px 14px; display: flex; gap: 12px; align-items: baseline; }
.menu h2 code { font-family: var(--mono); color: var(--prefix); font-size: 22px; }
.menu dl { margin: 0; padding: 10px 14px 12px; display: grid; grid-template-columns: auto 1fr; gap: 5px 16px; }
.menu dt { font-family: var(--mono); font-weight: 600; font-size: 18px; white-space: nowrap; }
.menu dd { margin: 0; font-size: 18px; }
"""

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
         'family=Roboto:wght@400;500;600;700&family=Roboto+Mono:wght@500;600&display=swap">')


def e(s):
    return html.escape(s, quote=True)


def band(cls, glyph, label):
    empty = "" if label else " empty"
    tcls = "t arrow" if label in "←↓↑→" and label else "t"
    return (f'<div class="band {cls}{empty}"><span class="g">{e(glyph)}</span>'
            f'<span class="{tcls}">{e(label)}</span></div>')


def key(k):
    sg, sl, pg, pl, cl, ll = KEYS[k]
    base = pg.lower() if len(pg) == 1 else pg
    return ('<div class="key">'
            + band("s", sg, sl) + band("p", pg, pl)
            + band("c", f"C-{base}" if cl else "", cl)
            + band("l", f"␣{base}" if ll else "", ll)
            + "</div>")


def cap(name, label, sub, width="", radius_right=False):
    style = ' style="border-radius: 8px 70px 8px 8px; align-items:flex-start"' if radius_right else ""
    return (f'<div class="key cap {width}"{style}><b>{e(name)}</b>'
            f'<span>{e(label)}</span><small>{e(sub)}</small></div>')


def page(title, body):
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>{e(title)}</title>'
            f'{FONTS}<style>{CSS}</style></head><body><div class="sheet">{body}</div></body></html>')


def header(title):
    return (f'<div class="head"><h1>{e(title)}</h1><div class="legend">'
            '<span><span class="chip s">Shift</span></span>'
            '<span><span class="chip p">key</span></span>'
            '<span><span class="chip c">C- ctrl</span></span>'
            '<span><span class="chip l">␣ space leader</span></span>'
            '</div></div>')


def keyboard():
    rows = []
    for i, r in enumerate(ROWS):
        cells = [key(k) for k in r]
        if i == 0:
            cells.append(cap("BACKSPACE", SPECIAL[2][1], SPECIAL[2][2], "wide", radius_right=False))
        if i == 2:
            cells.append(cap("ESC", SPECIAL[0][1], SPECIAL[0][2]))
        if i == 3:
            cells.append(cap("HOME / END", SPECIAL[3][1], SPECIAL[3][2], "wide"))
        rows.append('<div class="row">' + "".join(cells) + "</div>")
    bottom = (cap("TAB", SPECIAL[1][1], SPECIAL[1][2], "wide")
              + cap("SPACE", "leader", "menu below", "wide")
              + '<div class="spacer"></div><div class="spacer"></div>'
              + "".join(key(k) for k in EXTRA))
    rows.append('<div class="row">' + bottom + "</div>")
    return page("e qwerty keymap", header("e · qwerty keymap · normal mode") + "".join(rows))


def menus():
    blocks = []
    for keyname, title, items in MENUS:
        dl = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in items)
        blocks.append(f'<section class="menu"><h2><code>{e(keyname)}</code>{e(title)}</h2><dl>{dl}</dl></section>')
    return page("e qwerty menus", header("e · qwerty keymap · menus, alt, insert")
                + '<div class="menus">' + "".join(blocks) + "</div>")


def render(name, doc, height):
    src = HERE / f"{name}.html"
    src.write_text(doc)
    out = HERE / f"cheatsheet-{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", f"--window-size=2040,{height}",
                    "--virtual-time-budget=4000", f"--screenshot={out}", src.as_uri()],
                   check=True, capture_output=True)
    print("wrote", out.relative_to(HERE.parent.parent))


if __name__ == "__main__":
    render("keyboard", keyboard(), 1440)
    render("menus", menus(), 1000)
