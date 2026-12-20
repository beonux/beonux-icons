"""Export the web subset: the theme marks and the web glyphs.

Usage: python3 -m beonux_icons.web [--out build/web]

Writes ``<out>/ssg-themes/``, ``<out>/glyphs/``, ``<out>/icons/`` (the
web icon family in line, solid, duotone and flat, docs/STYLES.md) and
``<out>/flags/`` (the world flags, docs/FLAGS.md), published to
cloudcdn.pro (AGENTS.md rule 6). The marks, per keyword:

  <keyword>.svg            header logo: the Symbol in text-primary, Porcelain
                           or Dusk by the reader's colour scheme
  <keyword>-light.svg      the same, fixed for a light page
  <keyword>-dark.svg       the same, fixed for a dark page
  <keyword>-symbolic.svg   the same in currentColor, for inline SVG
  <keyword>-favicon.svg    browser tab: the 16 px drawing in the mark's hue,
                           deep on a light tab, light on a dark one
  <keyword>-icon.svg       touch and large icon: the full drawing in its hue
  index.json               every mark, its hue, inks, meaning and files

Every file is the plain glyph, with no tile: the squircle means "this
opens an app" (Design Guidelines 0.0.4, Icons, p. 33) and a website is not
one. The header logo sits in text, so it takes the text colour; the
favicon and icon carry the hue, the mark's identity (p. 34), walked to
4.5:1 on each theme's card, the bar for a coloured glyph (Tokens, accent,
p. 211), so they hold at least 3:1 on common light and dark tab bars.

The web glyphs (``glyphs/<name>.svg`` and ``glyphs/index.json``) are the
Symbols a website uses in its text and controls, each the ``-symbolic``
drawing of a catalogue icon (``web_glyphs.GLYPHS``) in currentColor, with
no tile either: the full drawing at 24 px, and the hand-tuned small one in
``glyphs/16/`` for 20 px and below. Only SVG is written (AGENTS.md rule 4).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import palette, render, web_glyphs
from .family import FAMILY
from .family import web as family_web
from .flags import web as flags_web
from .flags.names import NAMES
from .marks import SSG, Mark, hue_stops

FOLDER = "ssg-themes"
FLAGS_FOLDER = "flags"
LOGO_SIZE = 32  # header size: the full drawing (24 px and below use the small one), stroke 1.5 grid units
FAVICON_SIZE = 16  # a tab: the hand-tuned 16 px drawing, stroke 1.25 px
ICON_SIZE = 128  # the full drawing
INK_CONTRAST = palette.ACCENT_MIN_CONTRAST  # a coloured glyph on its ground: 4.5:1
SCHEME = "svg{{color:{light}}}@media (prefers-color-scheme:dark){{svg{{color:{dark}}}}}"


def _ink(theme: str) -> str:
    return palette.THEMES[theme]["text-primary"]


def symbolic(mark: Mark) -> str:
    """The Symbol in currentColor, stroked, for inline use."""
    return render.symbolic(mark.glyph, LOGO_SIZE, mark.title)


def fixed(mark: Mark, theme: str) -> str:
    """The Symbol inked in one theme's text-primary."""
    return symbolic(mark).replace("currentColor", _ink(theme))


def _scheme(svg: str, light: str, dark: str) -> str:
    """`svg` (in currentColor) inked `light` or `dark` by the reader's colour scheme."""
    head, rest = svg.split("<title>", 1)
    return f"{head}<style>{SCHEME.format(light=light, dark=dark)}</style><title>{rest}"


def adaptive(mark: Mark) -> str:
    """The Symbol that follows the reader's colour scheme, like the brand's favicon."""
    return _scheme(symbolic(mark), _ink("light"), _ink("dark"))


def hue_inks(hue: str) -> tuple[str, str]:
    """(light, dark): the hue's deep stop darkened, and its top stop lightened,
    to 4.5:1 on the Porcelain and Dusk cards."""
    top, bottom = hue_stops(hue)
    light = palette.ink_on(bottom, palette.THEMES["light"]["surface-card"], INK_CONTRAST)
    dark = palette.ink_off(top, palette.THEMES["dark"]["surface-card"], INK_CONTRAST)
    return light, dark


def coloured(mark: Mark, size: int) -> str:
    """The plain glyph in its hue, for a favicon (16) or an icon (128)."""
    return _scheme(render.symbolic(mark.glyph, size, mark.title), *hue_inks(mark.hue))


def files(mark: Mark) -> dict[str, str]:
    """Every file of one mark: name -> SVG text."""
    k = mark.keyword
    return {
        f"{k}.svg": adaptive(mark),
        f"{k}-light.svg": fixed(mark, "light"),
        f"{k}-dark.svg": fixed(mark, "dark"),
        f"{k}-symbolic.svg": symbolic(mark),
        f"{k}-favicon.svg": coloured(mark, FAVICON_SIZE),
        f"{k}-icon.svg": coloured(mark, ICON_SIZE),
    }


def _entry(mark: Mark, names: list[str]) -> dict[str, object]:
    return {
        "keyword": mark.keyword,
        "name": mark.name,
        "title": mark.title,
        "hue": mark.hue,
        "inks": dict(zip(("light", "dark"), hue_inks(mark.hue), strict=True)),
        "meaning": mark.meaning,
        "files": sorted(names),
    }


def _export_marks(out: Path) -> int:
    """Write the theme marks; return the number of SVG files."""
    root = out / FOLDER
    root.mkdir(parents=True, exist_ok=True)
    index, count = [], 0
    for mark in SSG.values():
        written = files(mark)
        for name, svg in written.items():
            (root / name).write_text(svg, encoding="utf-8")
        count += len(written)
        index.append(_entry(mark, list(written)))
    (root / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return count


def export(out: Path) -> int:
    """Write the web subset under ``out``; return the number of SVG files."""
    marks = _export_marks(out)
    glyphs = web_glyphs.export(out / web_glyphs.FOLDER)
    return marks + glyphs + family_web.export(out / family_web.FOLDER) + flags_web.export(out / FLAGS_FOLDER)


def main() -> None:
    """Export the theme marks and the web glyphs."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="build/web")
    args = ap.parse_args()
    count = export(Path(args.out))
    print(
        f"{FOLDER}: {len(SSG)} marks; {web_glyphs.FOLDER}: {len(web_glyphs.GLYPHS)} glyphs; "
        f"{family_web.FOLDER}: {len(FAMILY)} meanings in 4 styles; "
        f"{FLAGS_FOLDER}: {len(NAMES)} flags; {count} SVG files"
    )


if __name__ == "__main__":
    main()
