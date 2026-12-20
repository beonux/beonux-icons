"""Render the figures of the beonux icon guidelines (docs/guidelines/).

Usage: python3 -m tools.guide <out-dir> [--version 0.0.1] [--only name,...]

Each figure is drawn from the real generator output into
`guide-<name>-<version>.svg`, then rendered at 2x by rsvg-convert into
`guide-<name>-<version>.png` (3200 x 1800). The PNGs are published to
cloudcdn.pro under `beonux-icons/v1/images/` and never committed here; a
published name is never replaced, so a changed figure gets the next
version's name.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from . import guide_figs, guide_figs2
from .guide_draw import RSVG

FIGURES = {
    "overview": guide_figs.overview,
    "app-icon-anatomy": guide_figs.app_icon_anatomy,
    "app-icon-sizes": guide_figs.app_icon_sizes,
    "symbol-keylines": guide_figs.symbol_keylines,
    "symbol-pixel-fitting": guide_figs.symbol_pixel_fitting,
    "symbol-sizes": guide_figs.symbol_sizes,
    "color": guide_figs.color,
    **guide_figs2.FIGURES,
}


def main() -> None:
    """Write every figure (or the named ones) as SVG and 2x PNG."""
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--version", default="0.0.1")
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    names = args.only.split(",") if args.only else list(FIGURES)
    args.out.mkdir(parents=True, exist_ok=True)
    for name in names:
        svg, png = args.out / f"guide-{name}-{args.version}.svg", args.out / f"guide-{name}-{args.version}.png"
        svg.write_text(FIGURES[name](), encoding="utf-8")
        subprocess.run([RSVG, "-z", "2", str(svg), "-o", str(png)], check=True)  # noqa: S603 - fixed local tool, our own files
        print(png)


if __name__ == "__main__":
    main()
