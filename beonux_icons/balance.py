"""Measure the shell drawings: golden proportions and optical balance.

Everything here is read off the finished drawing, never declared:

* ``GOLDEN`` names two parts of each drawing. Their sizes are measured in
  half units; the smaller must be the larger divided by phi, phi squared
  or phi cubed, rounded to the half grid.
* The ink of every drawing is sampled four times per unit in each
  direction. The centre of that ink and the centre of the shape around it
  (its convex hull) must sit close to the middle of the grid.

``lean_source`` writes the measurements as statements for the Lean kernel,
which holds the limits. ``python -m beonux_icons.balance`` prints them.
"""

import itertools
import math
from collections.abc import Iterator

from .catalog import shell
from .glyphs.base import Glyph
from .glyphs.status_geom import Pt, flatten, inside, seg_dist

PER_UNIT = 4  # samples per grid unit, each way
HALF_STROKE = 0.75
MIDDLE = 12  # the centre of the 24 unit grid
ON_GRID = 0.05  # half units: the most a curve's flattening may lose
Sample = tuple[int, int]
Part = tuple[int, str]  # index into fill + line + dot (-1: the whole drawing), then w or h

#: larger part, smaller part, golden steps between them
GOLDEN: dict[str, tuple[Part, Part, int]] = {
    "pointer": ((-1, "h"), (-1, "w"), 1),
    "touch": ((-1, "h"), (-1, "w"), 1),
    "shapes": ((-1, "w"), (0, "w"), 1),
    "link": ((-1, "h"), (2, "w"), 1),
    "blocked": ((0, "w"), (1, "w"), 1),
    "add-circle": ((0, "w"), (2, "w"), 2),
    "effect-blur": ((0, "w"), (1, "w"), 1),
    "effect-motion": ((-1, "w"), (0, "w"), 1),
    "brush": ((-1, "w"), (1, "w"), 1),
    "sparkle": ((0, "w"), (1, "w"), 1),
    "drop": ((-1, "h"), (-1, "w"), 1),
    "border": ((0, "w"), (1, "w"), 1),
    "padding": ((0, "w"), (1, "w"), 2),
    "width": ((0, "w"), (1, "h"), 2),
    "height": ((0, "h"), (1, "w"), 2),
    "move": ((0, "h"), (2, "w"), 3),
    **dict.fromkeys(("go-up-right", "go-up-left", "go-down-right", "go-down-left"), ((0, "w"), (1, "w"), 1)),
    "aspect-ratio": ((0, "w"), (0, "h"), 1),
    "corner-radius": ((-1, "w"), (1, "w"), 1),
    "align-horizontal-center": ((0, "w"), (1, "w"), 1),
    "align-vertical-center": ((0, "h"), (1, "h"), 1),
    "unfold-more": ((-1, "h"), (-1, "w"), 1),
    "unfold-less": ((-1, "h"), (-1, "w"), 1),
    "key-return": ((-1, "w"), (-1, "h"), 1),
    "key-space": ((-1, "w"), (-1, "h"), 2),
    "qr-code": ((-1, "w"), (0, "w"), 2),
    "percent": ((-1, "w"), (0, "w"), 2),
    "switch-on": ((0, "w"), (0, "h"), 1),
    "switch-off": ((0, "w"), (0, "h"), 1),
    "explore": ((0, "w"), (1, "w"), 2),
    "announcement": ((0, "h"), (1, "h"), 2),
    "celebration": ((-1, "w"), (0, "w"), 1),
    "cake": ((0, "w"), (0, "h"), 1),
    "paw": ((-1, "w"), (0, "w"), 1),
    "flame": ((-1, "h"), (-1, "w"), 1),
    "gem": ((-1, "w"), (2, "w"), 2),
    "sunrise": ((0, "w"), (1, "w"), 1),
    "sunset": ((0, "w"), (1, "w"), 1),
    "moon-new": ((1, "w"), (2, "w"), 1),
    "moon-waxing-crescent": ((0, "w"), (1, "mid"), 3),
    "moon-waning-crescent": ((0, "w"), (1, "mid"), 3),
}

#: Drawings with no golden part of their own, and why.
INHERITED = {
    **dict.fromkeys(
        (
            "link-off",
            "cloud-off",
            "folder-off",
            "search-off",
            "music-off",
            "fingerprint-off",
            "touchpad-off",
            "usb-off",
            "view-pin-off",
        ),
        "an existing drawing crossed by the shared slash",
    ),
    "airplane-mode-disabled": "an existing drawing crossed by the shared slash",
    "user-disabled": "an existing drawing crossed by the shared slash",
    "contact-remove": "the family's person and minus badge",
    "cloud-download": "the family's cloud and arrow",
    "moon-first-quarter": "half a disc by definition",
    "moon-last-quarter": "half a disc by definition",
    "moon-waxing-gibbous": "the crescent's edge, mirrored",
    "moon-waning-gibbous": "the crescent's edge, mirrored",
    "moon-full": "a whole disc by definition",
}


def drawings() -> dict[str, Glyph]:
    """Every shell drawing by name."""
    return {name: icon.glyph for group in shell.ENTRIES.values() for name, icon in group.items()}


def _paths(glyph: Glyph) -> tuple[str, ...]:
    return glyph.fill + glyph.line + glyph.dot


def _span(path_points: list[Pt], side: str) -> float:
    if side == "mid":  # the width where the path crosses the middle line
        ring = zip(path_points, path_points[1:] + path_points[:1], strict=True)
        path_points = [
            min(pair, key=lambda p: abs(p[1] - MIDDLE))
            for pair in ring
            if (pair[0][1] > MIDDLE) != (pair[1][1] > MIDDLE)
        ]
        side = "w"
    values = [p[side == "h"] for p in path_points]
    return max(values) - min(values)


def size(glyph: Glyph, part: Part) -> int:
    """A part's measured size in half units; it must lie on the half grid."""
    index, side = part
    paths = _paths(glyph) if index < 0 else (_paths(glyph)[index],)
    raw = 2 * _span([p for d in paths for pts, _ in flatten(d, 0.02) for p in pts], side)
    if abs(raw - round(raw)) > ON_GRID:
        raise ValueError(f"part {part} measures {raw / 2:.3f} units, off the half grid")
    return round(raw)


def _box(pts: list[Pt], pad: float) -> Iterator[Sample]:
    """Samples of the box around some points, widened by pad."""
    ranges = []
    for axis in zip(*pts, strict=True):
        ranges.append(range(math.floor((min(axis) - pad) * PER_UNIT), math.ceil((max(axis) + pad) * PER_UNIT) + 1))
    return ((i, j) for i in ranges[0] for j in ranges[1])


def _centre(sample: Sample) -> Pt:
    return ((sample[0] + 0.5) / PER_UNIT, (sample[1] + 0.5) / PER_UNIT)


def _stroke(pts: list[Pt]) -> set[Sample]:
    found: set[Sample] = set()
    for a, b in itertools.pairwise(pts):
        found.update(s for s in _box([a, b], HALF_STROKE) if seg_dist(_centre(s), a, b) <= HALF_STROKE)
    return found


def ink(glyph: Glyph) -> set[Sample]:
    """The samples the drawing covers: strokes as lines, dots as solids."""
    found: set[Sample] = set()
    for d in glyph.fill + glyph.line:
        for pts, _ in flatten(d):
            found |= _stroke(pts)
    for d in glyph.dot:
        for pts, _ in flatten(d):
            found.update(s for s in _box(pts, 0) if inside(_centre(s), pts))
    return found


def _half_hull(points: list[Sample]) -> list[Sample]:
    out: list[Sample] = []
    for p in points:
        while len(out) > 1 and _cross(out[-2], out[-1], p) <= 0:
            out.pop()
        out.append(p)
    return out[:-1]


def _cross(o: Sample, a: Sample, b: Sample) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def moments(glyph: Glyph) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    """Exact integers for both centres: a weight and its two offsets.

    Offset divided by weight is the distance from the middle of the grid in
    eighths of a unit. The first triple is the ink, the second the hull.
    """
    middle = 24 * PER_UNIT
    points = sorted((2 * i + 1 - middle, 2 * j + 1 - middle) for i, j in ink(glyph))
    solid = (len(points), sum(x for x, _ in points), sum(y for _, y in points))
    hull = _half_hull(points) + _half_hull(points[::-1])
    area = mx = my = 0
    for a, b in zip(hull, hull[1:] + hull[:1], strict=True):
        turn = a[0] * b[1] - a[1] * b[0]
        area, mx, my = area + turn, mx + (a[0] + b[0]) * turn, my + (a[1] + b[1]) * turn
    return solid, (3 * area, mx, my)


HEADER = """/-
  SPDX-FileCopyrightText: 2026 Sebastien Rousseau
  SPDX-License-Identifier: MIT OR Apache-2.0

  Written by `make balance` from the finished drawings. Do not edit.
  Sizes are in half units. Balance is a weight and its two offsets.
-/
import BeonuxIconsProofs.Golden

namespace BeonuxIconsProofs.Golden
"""


def lean_source() -> str:
    """The measurements of every shell drawing as Lean theorems."""
    golden, balance = [], []
    for name, glyph in drawings().items():
        if name in GOLDEN:
            large, small, steps = GOLDEN[name]
            golden.append(f"  goldenStep {steps} {size(glyph, large)} {size(glyph, small)}  -- {name}")
        solid, hull = moments(glyph)
        balance.append(f"  balanced {_args(solid)} {_args(hull)}  -- {name}")
    parts = (("golden_parts", golden), ("optical_balance", balance))
    body = "\n".join(
        f"theorem {title} : ([\n" + _rows(rows) + "\n].all id) = true := by decide +kernel\n" for title, rows in parts
    )
    return f"{HEADER}\n{body}\nend BeonuxIconsProofs.Golden\n"


def _args(values: tuple[int, int, int]) -> str:
    return " ".join(f"({v})" if v < 0 else str(v) for v in values)


def _rows(rows: list[str]) -> str:
    """Lean list items: a comma before each comment, except on the last."""
    return "\n".join(r if r is rows[-1] else r.replace("  --", ",  --", 1) for r in rows)


if __name__ == "__main__":
    print(lean_source(), end="")
