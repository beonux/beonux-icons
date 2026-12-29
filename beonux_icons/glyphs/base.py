"""The glyph model: one source drawing feeds every tier.

A glyph is drawn once on the 24-unit grid and rendered as a Ceramic app
icon (glazed), a folder emboss, a document mark, a Mono tile and a
`-symbolic` icon. Parts:

* ``fill``: closed shapes. Stroked everywhere; glazed at 18% on Ceramic.
* ``line``: open strokes. Never glazed.
* ``dot``: small solid marks and solid halves (the only fills a Symbol
  may carry).
* ``small``: optional simplified drawing for the 16 and 24 px variants.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Glyph:
    fill: tuple[str, ...] = ()
    line: tuple[str, ...] = ()
    dot: tuple[str, ...] = ()
    small: Glyph | None = field(default=None, compare=False)
    held: bool = False  # hand-tuned: keep the drawing symmetric when fitted (fit._held)

    def strokes(self) -> int:
        """Count of stroked sub-paths (the 12-stroke rule)."""
        return sum(d.count("M") + d.count("m") for d in self.fill + self.line)


def drawn(fill=(), line=(), dot=(), small=None) -> Glyph:
    """Build a glyph; single strings are accepted for each part."""

    def tup(value):
        return (value,) if isinstance(value, str) else tuple(value)

    return Glyph(tup(fill), tup(line), tup(dot), small)


def held(glyph: Glyph) -> Glyph:
    """`glyph` hand-tuned to stay symmetric when fitted (``fit._held``)."""
    return replace(glyph, held=True)


def _number(v: float) -> str:
    text = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def circ(cx: float, cy: float, r: float) -> str:
    """A circle as a closed path (two arcs)."""
    return (
        f"M{_number(cx - r)} {_number(cy)}A{_number(r)} {_number(r)} 0 1 0 {_number(cx + r)} {_number(cy)}"
        f"A{_number(r)} {_number(r)} 0 1 0 {_number(cx - r)} {_number(cy)}Z"
    )


def rect(x: float, y: float, w: float, h: float, r: float = 0) -> str:
    """A rounded rectangle as a closed path."""
    if r <= 0:
        return f"M{_number(x)} {_number(y)}H{_number(x + w)}V{_number(y + h)}H{_number(x)}Z"
    r = min(r, w / 2, h / 2)
    return (
        f"M{_number(x + r)} {_number(y)}H{_number(x + w - r)}A{_number(r)} {_number(r)} 0 0 1 {_number(x + w)} {_number(y + r)}"
        f"V{_number(y + h - r)}A{_number(r)} {_number(r)} 0 0 1 {_number(x + w - r)} {_number(y + h)}"
        f"H{_number(x + r)}A{_number(r)} {_number(r)} 0 0 1 {_number(x)} {_number(y + h - r)}"
        f"V{_number(y + r)}A{_number(r)} {_number(r)} 0 0 1 {_number(x + r)} {_number(y)}Z"
    )


def poly(*pts: float, closed: bool = False) -> str:
    """A polyline from flat coordinates."""
    pairs = [f"{_number(pts[i])} {_number(pts[i + 1])}" for i in range(0, len(pts), 2)]
    return "M" + "L".join(pairs) + ("Z" if closed else "")


def arc(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    """An open arc from angle a0 to a1 in degrees (0 = east, clockwise)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{_number(x0)} {_number(y0)}A{_number(r)} {_number(r)} 0 {large} 1 {_number(x1)} {_number(y1)}"


def merge(*glyphs: Glyph) -> Glyph:
    """Overlay glyphs (used for badges and state variants)."""
    return Glyph(
        tuple(p for x in glyphs for p in x.fill),
        tuple(p for x in glyphs for p in x.line),
        tuple(p for x in glyphs for p in x.dot),
    )
