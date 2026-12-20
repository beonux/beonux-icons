"""Render catalogue entries to a PNG contact sheet for visual review.

Usage: python3 -m tools.sheet <catalog-module | marks> <out.png> [--size N] [--only name,...]

Each entry is shown at 128 (or --size), 32 and 16 px, plus its symbolic
at 24 and 16 px, on light and dark grounds. Needs rsvg-convert and magick.
"""

from __future__ import annotations

import argparse
import importlib
import shutil
import subprocess
import tempfile
from pathlib import Path

from beonux_icons import build, marks, render
from beonux_icons.catalog.spec import Icon, symbol

RSVG = shutil.which("rsvg-convert") or "/usr/bin/rsvg-convert"
MAGICK = shutil.which("magick") or "/usr/bin/magick"


def _full(icon: Icon, size: int) -> str:
    full = build._full_renderer(icon, build.variants()[0])
    return full(size, False) if full else render.symbolic(icon.symbolic_glyph, size, icon.title)


def _tiles(name: str, icon: Icon, size: int, tmp: Path) -> list[Path]:
    out = []
    for i, (svg, px, ground) in enumerate(
        [
            (_full(icon, size), size, "#F2ECE3"),
            (_full(icon, 32), 32, "#F2ECE3"),
            (_full(icon, 16), 16, "#F2ECE3"),
            (render.symbolic(icon.symbolic_glyph, 24, name).replace("currentColor", "#2A2320"), 24, "#F2ECE3"),
            (render.symbolic(icon.symbolic_glyph, 16, name).replace("currentColor", "#F1F0F8"), 16, "#0D0D18"),
        ]
    ):
        src, png = tmp / f"{name}-{i}.svg", tmp / f"{name}-{i}.png"
        src.write_text(svg)
        subprocess.run(  # noqa: S603 - fixed local tools, our own temp files
            [RSVG, "-w", str(px), "-h", str(px), "-b", ground, str(src), "-o", str(png)], check=True
        )
        out.append(png)
    return out


def _args() -> argparse.Namespace:
    ap = argparse.ArgumentParser()
    ap.add_argument("module")
    ap.add_argument("out")
    ap.add_argument("--size", type=int, default=96)
    ap.add_argument("--only", default="")
    return ap.parse_args()


def _entries(module: str) -> list[tuple[str, Icon]]:
    """A catalogue area's icons, or the theme marks as Symbols (a website is not an app: no tile)."""
    if module == "marks":
        return [(m.name, symbol(m.glyph, m.title)) for m in marks.SSG.values()]
    mod = importlib.import_module(f"beonux_icons.catalog.{module}")
    return [(n, i) for ctx in mod.ENTRIES.values() for n, i in ctx.items()]


def main() -> None:
    """Render the sheet."""
    args = _args()
    only = set(filter(None, args.only.split(",")))
    entries = [(n, i) for n, i in _entries(args.module) if not only or n in only]
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        rows = []
        for name, icon in entries:
            tiles = _tiles(name, icon, args.size, tmp)
            row = tmp / f"row-{len(rows)}.png"
            label = name[:28]
            subprocess.run(  # noqa: S603 - fixed local tools, our own temp files
                [
                    MAGICK,
                    *map(str, tiles),
                    "-bordercolor",
                    "#F2ECE3",
                    "-border",
                    "4x4",
                    "-background",
                    "#F2ECE3",
                    "-gravity",
                    "center",
                    "+append",
                    "-gravity",
                    "west",
                    "-splice",
                    "190x0",
                    "-pointsize",
                    "12",
                    "-annotate",
                    "+4+0",
                    label,
                    str(row),
                ],
                check=True,
            )
            rows.append(row)
        cols = max(1, min(4, len(rows) // 12 + 1))
        subprocess.run(  # noqa: S603 - fixed local tools, our own temp files
            [
                MAGICK,
                "montage",
                *map(str, rows),
                "-tile",
                f"{cols}x",
                "-geometry",
                "+8+4",
                "-background",
                "#F2ECE3",
                args.out,
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
