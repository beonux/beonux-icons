"""Shared shapes for status glyphs: ring, rounded triangle, star, crescent, cloud.

Each is a plain function of the 24-unit grid, so families stay consistent
(every round status sits in the same r = 8 ring, every alert uses the
shield's alert mark).
"""

from __future__ import annotations

import math

from .base import _number, circ
from .core import SYM

RING = circ(12, 12, 8)

# The shield's own alert mark (core.SYM["security-alert"]), reused everywhere.
ALERT_LINE = SYM["security-alert"].line[0]
ALERT_DOT = SYM["security-alert"].dot[0]


def _point(p: tuple[float, float]) -> str:
    return f"{_number(p[0])} {_number(p[1])}"


def rounded(pts: list[tuple[float, float]], r: float) -> str:
    """A closed polygon with every corner rounded by a circular arc of radius r."""
    n = len(pts)
    cmds = []
    for i in range(n):
        prev, cur, nxt = pts[i - 1], pts[i], pts[(i + 1) % n]
        a = math.atan2(prev[1] - cur[1], prev[0] - cur[0])
        b = math.atan2(nxt[1] - cur[1], nxt[0] - cur[0])
        half = abs((a - b + math.pi) % (2 * math.pi) - math.pi) / 2
        cut = r / math.tan(half)
        p_in = (cur[0] + cut * math.cos(a), cur[1] + cut * math.sin(a))
        p_out = (cur[0] + cut * math.cos(b), cur[1] + cut * math.sin(b))
        cross = (cur[0] - prev[0]) * (nxt[1] - cur[1]) - (cur[1] - prev[1]) * (nxt[0] - cur[0])
        cmds.append(
            ("M" if i == 0 else "L")
            + _point(p_in)
            + f"A{_number(r)} {_number(r)} 0 0 {1 if cross > 0 else 0} "
            + _point(p_out)
        )
    return "".join(cmds) + "Z"


TRIANGLE = rounded([(12, 3.8), (20.8, 19.5), (3.2, 19.5)], 2)


def star_points(cx: float = 12, cy: float = 12.6, ro: float = 8.6, ri: float = 4.0) -> list[tuple[float, float]]:
    """A five-point star, point up."""
    pts = []
    for i in range(10):
        r = ro if i % 2 == 0 else ri
        t = math.radians(-90 + 36 * i)
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


STAR = rounded(star_points(), 0.9)
STAR_IN = circ(12, 12.6, 1.6)  # small: a star in the star clots at 16 points, and looks heavier than its neighbours
_SP = star_points()
STAR_LEFT = rounded([_SP[0], _SP[9], _SP[8], _SP[7], _SP[6], _SP[5]], 0.9)


def crescent(c: tuple[float, float], r: float, o: tuple[float, float], ro: float) -> str:
    """The part of circle (c, r) outside circle (o, ro), as one closed path."""
    (cx, cy), (ox, oy) = c, o
    d = math.dist((cx, cy), (ox, oy))
    a = (r * r - ro * ro + d * d) / (2 * d)
    h = math.sqrt(max(0.0, r * r - a * a))
    ux, uy = (ox - cx) / d, (oy - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    p1, p2 = (mx + h * uy, my - h * ux), (mx - h * uy, my + h * ux)
    return f"M{_point(p1)}A{_number(r)} {_number(r)} 0 1 0 {_point(p2)}A{_number(ro)} {_number(ro)} 0 0 1 {_point(p1)}Z"


MOON = crescent((11.2, 12.8), 7.6, (16.4, 7.8), 6)


def cloud(dx: float = 0, dy: float = 0) -> str:
    """A flat-bottomed cloud, 16 wide and 9.5 tall (3.5..19.5 x 9..18.5 at rest)."""

    def place(x: float, y: float) -> str:
        return f"{_number(x + dx)} {_number(y + dy)}"

    return f"M{place(7.5, 18.5)}A3.6 3.6 0 0 1 {place(6.9, 11.4)}A5.2 5.2 0 0 1 {place(16.6, 10.3)}A4.1 4.1 0 0 1 {place(16.5, 18.5)}Z"
