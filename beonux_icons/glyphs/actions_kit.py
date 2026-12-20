"""Shared vocabulary for action glyphs: one arrow head, one page, one envelope.

Every action family draws from these parts so the set reads as one hand:

* ``head``: the single arrow head (an open 90-degree chevron) used by every
  arrow, curved or straight, at two sizes (``S`` for full arrows, ``SB`` in
  badges).
* ``PAGE`` / ``PAGE_CUT``: the one document silhouette (the shield's 13 x 17
  box), whole or with its lower-right corner opened for a badge.
* ``ENVELOPE`` / ``ENV_CUT``: the one envelope, landscape keyline.
* ``badge_*``: action marks drawn in the opened corner (centre ``BX, BY``).
  A badge is never boxed: the base shape stops short of it instead.
* ``turn`` / ``flip`` / ``shift``: rigid transforms of a glyph, so a family
  (go-up from go-next, call-stop from call-start) shares one geometry.
"""

from __future__ import annotations

import math
import re

from .base import Glyph, arc, circ, poly, rect

S = 3.5  # arrow head arm (each axis) for full-size arrows
SB = 2.5  # arrow head arm for arrows inside badges
BX, BY = 17.0, 17.0  # badge centre
_K = math.sqrt(2)


# --- transforms ---------------------------------------------------------
_TOKEN = re.compile(r"[A-Za-z]|-?\d*\.?\d+")
_ARITY = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}


def _num(v: float) -> str:
    text = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if text in {"-0", ""} else text


def _pairs(vals: list[float], fn) -> list[float]:
    out: list[float] = []
    for i in range(0, len(vals), 2):
        out.extend(fn(vals[i], vals[i + 1]))
    return out


def _segment(cmd: str, vals: list[float], cur: tuple[float, float], tf: tuple):
    """Transform one absolute command; tf is (point map, reflects, radius scale)."""
    fn, rev, k = tf
    if cmd == "H":
        cmd, vals = "L", [vals[0], cur[1]]
    elif cmd == "V":
        cmd, vals = "L", [cur[0], vals[0]]
    if cmd == "A":
        rx, ry, rot, large, sweep, x, y = vals
        nx, ny = fn(x, y)
        return "A", [rx * k, ry * k, rot, large, (1 - sweep) if rev else sweep, nx, ny], (x, y)
    end = (vals[-2], vals[-1]) if vals else cur
    return cmd, _pairs(vals, fn), end


def xform(d: str, fn, rev: bool = False, k: float = 1.0) -> str:
    """Apply a point map to an absolute path (uppercase commands only)."""
    toks = _TOKEN.findall(d)
    out, cur, i, start = [], (0.0, 0.0), 0, (0.0, 0.0)
    while i < len(toks):
        cmd = toks[i]
        n = _ARITY[cmd]
        vals = [float(t) for t in toks[i + 1 : i + 1 + n]]
        i += 1 + n
        c2, v2, cur = _segment(cmd, vals, cur, (fn, rev, k))
        if cmd == "M":
            start = cur
        if cmd == "Z":
            cur = start
        out.append(c2 + " ".join(_num(v) for v in v2))
    return "".join(out)


def _map(glyph: Glyph, fn, rev: bool, k: float = 1.0) -> Glyph:
    small = _map(glyph.small, fn, rev, k) if glyph.small is not None else None
    return Glyph(
        tuple(xform(d, fn, rev, k) for d in glyph.fill),
        tuple(xform(d, fn, rev, k) for d in glyph.line),
        tuple(xform(d, fn, rev, k) for d in glyph.dot),
        small,
    )


def turn(glyph: Glyph, quarter: int = 1) -> Glyph:
    """Rotate clockwise by quarter turns about the grid centre."""
    for _ in range(quarter % 4):
        glyph = _map(glyph, lambda x, y: (24 - y, x), False)
    return glyph


def flip(glyph: Glyph, vertical: bool = False) -> Glyph:
    """Mirror left-right (or top-bottom) about the grid centre."""
    fn = (lambda x, y: (x, 24 - y)) if vertical else (lambda x, y: (24 - x, y))
    return _map(glyph, fn, True)


def spin(glyph: Glyph, deg: float) -> Glyph:
    """Rotate by any angle about the grid centre (for handsets and the like)."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return _map(glyph, lambda x, y: (12 + (x - 12) * c - (y - 12) * s, 12 + (x - 12) * s + (y - 12) * c), False)


def scale(glyph: Glyph, k: float) -> Glyph:
    """Scale about the grid centre (arc radii included)."""
    return _map(glyph, lambda x, y: (12 + (x - 12) * k, 12 + (y - 12) * k), False, k)


def shift(glyph: Glyph, dx: float, dy: float) -> Glyph:
    """Translate a glyph."""
    return _map(glyph, lambda x, y: (x + dx, y + dy), False)


# --- arrows -------------------------------------------------------------
def head(x: float, y: float, ang: float, s: float = S) -> str:
    """The beonux arrow head: an open right-angle chevron, tip at (x, y)."""
    k = s * _K
    a1, a2 = math.radians(ang + 135), math.radians(ang - 135)
    return poly(x + k * math.cos(a1), y + k * math.sin(a1), x, y, x + k * math.cos(a2), y + k * math.sin(a2))


def arrow(x0: float, y0: float, x1: float, y1: float, s: float = S) -> tuple[str, str]:
    """A straight arrow from (x0, y0) to its tip (x1, y1)."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return (poly(x0, y0, x1, y1), head(x1, y1, ang, s))


def arc_arrow(circle: tuple[float, float, float], a0: float, a1: float, s: float = S, tip_end: bool = True):
    """A clockwise arc a0 -> a1 on circle (cx, cy, r), head at the a1 end (or a0 end)."""
    cx, cy, r = circle
    at = a1 if tip_end else a0
    x, y = cx + r * math.cos(math.radians(at)), cy + r * math.sin(math.radians(at))
    # tangent, nudged 8 degrees inward so the head sits on the curve
    ang = at + 90 - 8 if tip_end else at - 90 + 8
    return (arc(cx, cy, r, a0, a1), head(x, y, ang, s))


# --- bases ----------------------------------------------------------------
PAGE = (
    "M7.5 3.5H14L18.5 8V18.5A2 2 0 0 1 16.5 20.5H7.5A2 2 0 0 1 5.5 18.5V5.5A2 2 0 0 1 7.5 3.5Z",
    poly(14, 3.5, 14, 8, 18.5, 8),
)
PAGE_CUT = (
    "M11 20.5H5.5A2 2 0 0 1 3.5 18.5V5.5A2 2 0 0 1 5.5 3.5H12L16.5 8V11.5",
    poly(12, 3.5, 12, 8, 16.5, 8),
)
ENVELOPE = (rect(3.5, 5.5, 17, 13, 2), poly(4.5, 7, 12, 12.5, 19.5, 7))
ENV_CUT = (
    "M11 17.5H5.5A2 2 0 0 1 3.5 15.5V6.5A2 2 0 0 1 5.5 4.5H17.5A2 2 0 0 1 19.5 6.5V11",
    poly(4.5, 6, 11.5, 11, 18.5, 6),
)
FOLDER = (
    "M3.5 17.5V6.5A2 2 0 0 1 5.5 4.5H9.5L11.5 6.5H18.5A2 2 0 0 1 20.5 8.5V17.5A2 2 0 0 1 18.5 19.5H5.5A2 2 0 0 1 3.5 17.5Z",
)
FOLDER_CUT = ("M11 19.5H5.5A2 2 0 0 1 3.5 17.5V6.5A2 2 0 0 1 5.5 4.5H9.5L11.5 6.5H18.5A2 2 0 0 1 20.5 8.5V11",)
LENS = (circ(10.5, 10.5, 5.5), "M14.6 14.6L19 19")  # core search geometry
WINDOW = rect(3.5, 4.5, 17, 15, 2.5)  # core FILES frame


# --- badges (drawn in the opened corner, centre BX, BY) -------------------
def badge_plus() -> tuple[str, ...]:
    return (f"M{BX} {BY - 3.5}V{BY + 3.5}M{BX - 3.5} {BY}H{BX + 3.5}",)


def badge_minus() -> tuple[str, ...]:
    return (f"M{BX - 3.5} {BY}H{BX + 3.5}",)


def badge_check() -> tuple[str, ...]:
    return (poly(BX - 3.5, BY, BX - 1, BY + 2.5, BX + 3.5, BY - 2),)


def badge_x() -> tuple[str, ...]:
    return (f"M{BX - 2.5} {BY - 2.5}L{BX + 2.5} {BY + 2.5}M{BX + 2.5} {BY - 2.5}L{BX - 2.5} {BY + 2.5}",)


def badge_down() -> tuple[str, ...]:
    return (*arrow(BX, BY - 3.5, BX, BY + 1.5, SB), f"M{BX - 3.5} {BY + 3.5}H{BX + 3.5}")


def badge_up() -> tuple[str, ...]:
    return (*arrow(BX, BY + 2, BX, BY - 3.5, SB), f"M{BX - 3.5} {BY + 3.5}H{BX + 3.5}")


def badge_right() -> tuple[str, ...]:
    return arrow(BX - 3.5, BY, BX + 3.5, BY, SB)


def badge_out() -> tuple[str, ...]:
    """An arrow leaving the corner: export."""
    return arrow(BX - 3, BY + 3, BX + 3, BY - 3, SB)


def badge_in() -> tuple[str, ...]:
    """An arrow entering the corner: import (badge_out reversed)."""
    return arrow(BX + 3, BY - 3, BX - 3, BY + 3, SB)


def badge_sync() -> tuple[str, ...]:
    return (*arrow(BX - 2, BY + 3.5, BX - 2, BY - 3.5, 2), *arrow(BX + 2, BY - 3.5, BX + 2, BY + 3.5, 2))


def badge_clock() -> tuple[str, ...]:
    return (circ(BX, BY, 3.75), poly(BX, BY - 2, BX, BY, BX + 1.5, BY + 1))


def badge_lens() -> tuple[str, ...]:
    return (circ(BX - 0.75, BY - 0.75, 2.75), f"M{BX + 1.3} {BY + 1.3}L{BX + 3.5} {BY + 3.5}")


def badge_ban() -> tuple[str, ...]:
    return (circ(BX, BY, 3.75), f"M{BX - 2.6} {BY + 2.6}L{BX + 2.6} {BY - 2.6}")


def badge_undo() -> tuple[str, ...]:
    return arc_arrow((BX, BY, 3.25), 200, 120, SB, tip_end=False)


def badge_pencil() -> tuple[str, ...]:
    return (
        poly(
            BX - 3.5,
            BY + 3.5,
            BX - 3.5,
            BY + 1.5,
            BX + 1.5,
            BY - 3.5,
            BX + 3.5,
            BY - 1.5,
            BX - 1.5,
            BY + 3.5,
            closed=True,
        ),
    )


def badge_excl() -> tuple[tuple[str, ...], tuple[str, ...]]:
    """An alert mark (line plus dot), as in core security-alert."""
    return (f"M{BX} {BY - 3.5}V{BY + 0.5}",), (circ(BX, BY + 3, 0.9),)


def badge_dot() -> str:
    return circ(BX + 0.5, BY - 10.5, 1.4)
