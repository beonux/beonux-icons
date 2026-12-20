"""Export the web subset: each theme mark as a header logo and a favicon.

Usage: python3 -m beonux_icons.web [--out build/web]

Writes ``<out>/ssg-themes/`` (published to cloudcdn.pro, AGENTS.md rule 6):

  <keyword>.svg            header logo: the Symbol in text-primary, Porcelain
                           or Dusk by the reader's colour scheme
  <keyword>-light.svg      the same, fixed for a light page
  <keyword>-dark.svg       the same, fixed for a dark page
  <keyword>-symbolic.svg   the same in currentColor, for inline SVG
  <keyword>-favicon.svg    browser tab: the Ceramic tile at its 16 px tuning
  <keyword>-icon.svg       touch and app icon: the Ceramic master (128)
  index.json               every mark, its hue, meaning and files

A header logo sits beside the site's name, in text, so it is a Symbol; a
favicon stands for the site the way an app icon does, so it is a Ceramic
tile (Design Guidelines 0.0.4, Icons, "Do and don't", p. 38). Only SVG is
written (AGENTS.md rule 4).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import palette, render
from .marks import SSG, Mark

FOLDER = "ssg-themes"
LOGO_SIZE = 32  # header size: the full drawing (24 px and below use the small one), stroke 1.5 grid units
FAVICON_SIZE = 16  # a tab: the hand-tuned 16 px tile
ICON_SIZE = 128  # the Ceramic master
SCHEME = "svg{{color:{light}}}@media (prefers-color-scheme:dark){{svg{{color:{dark}}}}}"


def _ink(theme: str) -> str:
    return palette.THEMES[theme]["text-primary"]


def symbolic(mark: Mark) -> str:
    """The Symbol in currentColor, stroked, for inline use."""
    return render.symbolic(mark.glyph, LOGO_SIZE, mark.title)


def fixed(mark: Mark, theme: str) -> str:
    """The Symbol inked in one theme's text-primary."""
    return symbolic(mark).replace("currentColor", _ink(theme))


def adaptive(mark: Mark) -> str:
    """The Symbol that follows the reader's colour scheme, like the brand's favicon."""
    style = SCHEME.format(light=_ink("light"), dark=_ink("dark"))
    svg = symbolic(mark)
    head, rest = svg.split("<title>", 1)
    return f"{head}<style>{style}</style><title>{rest}"


def files(mark: Mark) -> dict[str, str]:
    """Every file of one mark: name -> SVG text."""
    k = mark.keyword
    return {
        f"{k}.svg": adaptive(mark),
        f"{k}-light.svg": fixed(mark, "light"),
        f"{k}-dark.svg": fixed(mark, "dark"),
        f"{k}-symbolic.svg": symbolic(mark),
        f"{k}-favicon.svg": render.ceramic(mark.glyph, mark.hue, mark.title, FAVICON_SIZE),
        f"{k}-icon.svg": render.ceramic(mark.glyph, mark.hue, mark.title, ICON_SIZE),
    }


def _entry(mark: Mark, names: list[str]) -> dict[str, object]:
    return {
        "keyword": mark.keyword,
        "name": mark.name,
        "title": mark.title,
        "hue": mark.hue,
        "meaning": mark.meaning,
        "files": sorted(names),
    }


def export(out: Path) -> int:
    """Write the web subset under ``out``; return the number of SVG files."""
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


def main() -> None:
    """Export every theme mark."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="build/web")
    args = ap.parse_args()
    count = export(Path(args.out))
    print(f"{FOLDER}: {len(SSG)} marks, {count} SVG files")


if __name__ == "__main__":
    main()
