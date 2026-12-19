"""Superellipse outline, exactly as the Iconography section specifies.

Tile: superellipse n = 5, centred on the 128 canvas, half-size 54.
Outline: 48 samples joined by uniform Catmull-Rom cubics, never a
polyline. Matches the shipped Design System masters byte for byte.
"""

from __future__ import annotations

import math
from functools import lru_cache

CANVAS = 128
CENTRE = 64.0
HALF = 54.0
EXPONENT = 5.0
SAMPLES = 48


def _point(t: float, half: float) -> tuple[float, float]:
    c, s = math.cos(t), math.sin(t)
    x = math.copysign(abs(c) ** (2 / EXPONENT), c) * half
    y = math.copysign(abs(s) ** (2 / EXPONENT), s) * half
    return CENTRE + x, CENTRE + y


@lru_cache(maxsize=8)
def squircle(half: float = HALF) -> str:
    """The tile outline at ``half`` (54 for the tile, 53.3 for the rim)."""
    pts = [_point(2 * math.pi * k / SAMPLES, half) for k in range(SAMPLES)]
    out = [f"M{pts[0][0]:.2f} {pts[0][1]:.2f}"]
    for i in range(SAMPLES):
        p0, p1 = pts[i - 1], pts[i]
        p2, p3 = pts[(i + 1) % SAMPLES], pts[(i + 2) % SAMPLES]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out.append(f"C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}")
    return " ".join(out) + "Z"
