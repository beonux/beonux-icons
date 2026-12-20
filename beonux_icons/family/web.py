"""Export the web icon family to ``<out>/icons/`` for cloudcdn.pro.

Layout (docs/STYLES.md, "On cloudcdn.pro"):

  icons/<style>/<name>.svg       24 px, the full drawing; scales up cleanly
  icons/<style>/16/<name>.svg    16 px, the hand-tuned small drawing, for 20 px and below
  icons/sprite/<style>.svg       every meaning as <symbol id="bx-<name>">
  icons/sprite/<style>-16.svg    the same at 16 px
  icons/index.json               every meaning: title, category, hue, source, aliases, files

Only SVG is written (AGENTS.md rule 4); every file is scanned by
``make web-check``.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from .. import catalog
from . import FAMILY, line_glyph
from . import render as R
from .model import Meaning

FOLDER = "icons"
SPRITE = "sprite"
_SVG = re.compile(
    r'<svg [^>]*viewBox="0 0 24 24" width="\d+" height="\d+"(?P<attrs>[^>]*)><title>[^<]*</title>(?P<body>.*)</svg>\n',
    re.S,
)


def svg(meaning: Meaning, style: str, size: int, reg: catalog.Registry | None = None) -> str:
    """One meaning in one style at 24 or 16 px."""
    title = meaning.title
    if style == "line":
        return R.line(line_glyph(meaning, reg), size, title)
    if style == "duotone":
        return R.duotone(line_glyph(meaning, reg), meaning.duotone, size, title)
    if style == "solid":
        return R.solid(meaning.solid, size, title)
    return R.flat(meaning.flat, meaning.hue, size, title)


def path(name: str, style: str, size: int) -> str:
    """A file's path under ``icons/``."""
    return f"{style}/{name}.svg" if size == R.SIZES[0] else f"{style}/{size}/{name}.svg"


def symbol(name: str, text: str) -> str:
    """A file as a sprite ``<symbol>``: its root attributes on an inner group."""
    m = _SVG.fullmatch(text)
    if m is None:
        raise ValueError(f"{name}: not a family SVG")
    return f'<symbol id="bx-{name}" viewBox="0 0 24 24"><g{m["attrs"]}>{m["body"]}</g></symbol>'


def _entry(meaning: Meaning) -> dict[str, object]:
    return {
        "name": meaning.name,
        "title": meaning.title,
        "category": meaning.category,
        "hue": meaning.hue,
        "source": meaning.source,
        "aliases": list(meaning.aliases),
        "since": meaning.since,
        "files": {s: {str(z): path(meaning.name, s, z) for z in R.SIZES} for s in R.STYLES},
    }


def _sprite(symbols: list[str]) -> str:
    return f"<svg {R.render.SVG_NS}>{''.join(symbols)}</svg>\n"


def export(root: Path) -> int:
    """Write every style, size, sprite and the index under ``root``; return the SVG count."""
    reg = catalog.load()
    sprites: dict[str, list[str]] = {}
    count = 0
    for meaning in FAMILY.values():
        for style in R.STYLES:
            for size in R.SIZES:
                text = svg(meaning, style, size, reg)
                target = root / path(meaning.name, style, size)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
                key = style if size == R.SIZES[0] else f"{style}-{size}"
                sprites.setdefault(key, []).append(symbol(meaning.name, text))
                count += 1
    (root / SPRITE).mkdir(parents=True, exist_ok=True)
    for key, symbols in sprites.items():
        (root / SPRITE / f"{key}.svg").write_text(_sprite(symbols), encoding="utf-8")
    index = {"styles": list(R.STYLES), "sizes": list(R.SIZES), "icons": [_entry(m) for m in FAMILY.values()]}
    (root / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return count + len(sprites)
