"""Geometry helpers for status glyphs: transform, dash, knock out.

Status families are built from the canonical Symbols in ``core.SYM``.
These helpers change those exact drawings without redrawing them:

* ``xform`` moves and scales a path exactly (uniform scale).
* ``split`` and ``dashes`` cut a single cubic into exact sub-curves, so a
  "ghost" (inactive) level keeps the master's curve.
* ``knock`` clears a gap around a badge or a slash, the way a mask would,
  by flattening only the paths that are actually crossed.

Only absolute commands (M L H V C A Z) are handled: every glyph helper
and every core master emits those.
"""

from __future__ import annotations

import bisect
import itertools
import math
import re
from collections.abc import Callable, Iterable

from .base import Glyph, _number

Pt = tuple[float, float]
TIE = 1e-9  # grid units: distances closer than this are equal (trig noise is ~1e-15)
_TOKEN = re.compile(r"[MLHVCAZ]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?")
_ARITY = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "A": 7, "Z": 0}


def parse(d: str) -> list[tuple[str, list[float]]]:
    """Split a path into (command, numbers) pairs, expanding repeats."""
    out: list[tuple[str, list[float]]] = []
    cmd, nums = "", []
    for tok in [*_TOKEN.findall(d), "Z!"]:
        if tok[0].isalpha():
            out.extend(_chunks(cmd, nums))
            cmd, nums = tok, []
        else:
            nums.append(float(tok))
    return [c for c in out if c[0] != "Z!"]


def _chunks(cmd: str, nums: list[float]) -> list[tuple[str, list[float]]]:
    if not cmd:
        return []
    k = _ARITY.get(cmd, 0)
    if k == 0:
        return [(cmd, [])]
    parts = [(cmd, nums[i : i + k]) for i in range(0, len(nums), k)]
    if cmd == "M":  # implicit lineto after the first pair
        parts = [parts[0]] + [("L", p[1]) for p in parts[1:]]
    return parts


def xform(d: str, s: float = 1, tx: float = 0, ty: float = 0) -> str:
    """Scale by s (about the origin) then translate; exact for every command."""

    def point(x: float, y: float) -> str:
        return f"{_number(x * s + tx)} {_number(y * s + ty)}"

    out = []
    for cmd, a in parse(d):
        if cmd in "ML":
            out.append(cmd + point(*a))
        elif cmd == "H":
            out.append(f"H{_number(a[0] * s + tx)}")
        elif cmd == "V":
            out.append(f"V{_number(a[0] * s + ty)}")
        elif cmd == "C":
            out.append(f"C{point(a[0], a[1])} {point(a[2], a[3])} {point(a[4], a[5])}")
        elif cmd == "A":
            out.append(
                f"A{_number(a[0] * s)} {_number(a[1] * s)} {_number(a[2])} {int(a[3])} {int(a[4])} {point(a[5], a[6])}"
            )
        else:
            out.append("Z")
    return "".join(out)


def xglyph(glyph: Glyph, s: float = 1, tx: float = 0, ty: float = 0) -> Glyph:
    """Move and scale a whole glyph (the ``small`` drawing is dropped)."""

    def moved(parts: tuple[str, ...]) -> tuple[str, ...]:
        return tuple(xform(d, s, tx, ty) for d in parts)

    return Glyph(moved(glyph.fill), moved(glyph.line), moved(glyph.dot))


# --- cubic subdivision (exact) -----------------------------------------
def _lerp(a: Pt, b: Pt, t: float) -> Pt:
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _cubic(d: str) -> list[Pt]:
    (_, m), (_, c) = parse(d)[:2]
    return [(m[0], m[1]), (c[0], c[1]), (c[2], c[3]), (c[4], c[5])]


def _sub(p: list[Pt], t0: float, t1: float) -> list[Pt]:
    """The part of cubic p between t0 and t1 (de Casteljau, twice)."""

    def head(q: list[Pt], t: float) -> list[Pt]:
        a, b, c = _lerp(q[0], q[1], t), _lerp(q[1], q[2], t), _lerp(q[2], q[3], t)
        ab, bc = _lerp(a, b, t), _lerp(b, c, t)
        return [q[0], a, ab, _lerp(ab, bc, t)]

    def tail(q: list[Pt], t: float) -> list[Pt]:
        return list(reversed(head(list(reversed(q)), 1 - t)))

    q = head(p, t1)
    return tail(q, t0 / t1) if t1 > 0 else [p[0]] * 4


def _cstr(q: list[Pt]) -> str:
    return f"M{_number(q[0][0])} {_number(q[0][1])}C" + " ".join(f"{_number(x)} {_number(y)}" for x, y in q[1:])


def split(d: str, t0: float, t1: float) -> str:
    """The exact sub-curve of a one-segment cubic path ``M..C..``."""
    return _cstr(_sub(_cubic(d), t0, t1))


def dashes(d: str, n: int, gap: float = 0.16) -> tuple[str, ...]:
    """A cubic as n equal dashes: the 'ghost' of an inactive level."""
    step = 1 / n
    return tuple(split(d, i * step + gap / 2, (i + 1) * step - gap / 2) for i in range(n))


# --- flattening ---------------------------------------------------------
def _arc_pts(p0: Pt, a: list[float], step: float) -> list[Pt]:
    """Points along an SVG elliptical arc (circular arcs only: rx == ry)."""
    r, large, sweep, (x1, y1) = a[0], int(a[3]), int(a[4]), (a[5], a[6])
    dx, dy = (p0[0] - x1) / 2, (p0[1] - y1) / 2
    r = max(r, math.hypot(dx, dy))
    h = math.sqrt(max(0.0, r * r / (dx * dx + dy * dy) - 1)) if (dx or dy) else 0.0
    sign = -1 if large == sweep else 1
    cx = (p0[0] + x1) / 2 + sign * h * dy
    cy = (p0[1] + y1) / 2 - sign * h * dx
    t0 = math.atan2(p0[1] - cy, p0[0] - cx)
    t1 = math.atan2(y1 - cy, x1 - cx)
    span = (t1 - t0) % (2 * math.pi) if sweep else -((t0 - t1) % (2 * math.pi))
    n = max(2, int(abs(span) * r / step))
    return [(cx + r * math.cos(t0 + span * i / n), cy + r * math.sin(t0 + span * i / n)) for i in range(1, n + 1)]


def _cubic_pts(p0: Pt, a: list[float], step: float) -> list[Pt]:
    q = [p0, (a[0], a[1]), (a[2], a[3]), (a[4], a[5])]
    length = sum(math.dist(q[i], q[i + 1]) for i in range(3))
    n = max(2, int(length / step))
    out = []
    for i in range(1, n + 1):
        t = i / n
        u = 1 - t
        out.append(
            (
                u**3 * q[0][0] + 3 * u * u * t * q[1][0] + 3 * u * t * t * q[2][0] + t**3 * q[3][0],
                u**3 * q[0][1] + 3 * u * u * t * q[1][1] + 3 * u * t * t * q[2][1] + t**3 * q[3][1],
            )
        )
    return out


def _line_pts(p0: Pt, p1: Pt, step: float) -> list[Pt]:
    n = max(1, int(math.dist(p0, p1) / step))
    return [_lerp(p0, p1, i / n) for i in range(1, n + 1)]


def _next_pts(cur: Pt, cmd: str, a: list[float], step: float) -> list[Pt]:
    if cmd == "C":
        return _cubic_pts(cur, a, step)
    if cmd == "A":
        return _arc_pts(cur, a, step)
    target = {"L": lambda: (a[0], a[1]), "H": lambda: (a[0], cur[1]), "V": lambda: (cur[0], a[0])}[cmd]()
    return _line_pts(cur, target, step)


def flatten(d: str, step: float = 0.12) -> list[tuple[list[Pt], bool]]:
    """Sub-paths as dense point lists, with a closed flag."""
    subs: list[tuple[list[Pt], bool]] = []
    pts: list[Pt] = []
    for cmd, a in parse(d):
        if cmd == "M":
            if pts:
                subs.append((pts, False))
            pts = [(a[0], a[1])]
        elif cmd == "Z":
            pts += _line_pts(pts[-1], pts[0], step)
            subs.append((pts, True))
            pts = [pts[0]]
        else:
            pts += _next_pts(pts[-1], cmd, a, step)
    if len(pts) > 1:
        subs.append((pts, False))
    return subs


def _simplify(pts: list[Pt], tol: float = 0.015) -> list[Pt]:
    """Ramer-Douglas-Peucker: drop points the eye cannot see.

    Of points equally far from the chord (a symmetric arc has pairs), the
    first is kept; ``TIE`` absorbs the last digit of the platform's
    trigonometry, so every platform keeps the same one.
    """
    if len(pts) < 3:
        return pts
    far, idx = 0.0, 0
    for i in range(1, len(pts) - 1):
        dist = seg_dist(pts[i], pts[0], pts[-1])
        if dist > far + TIE:
            far, idx = dist, i
    if far <= tol:
        return [pts[0], pts[-1]]
    return _simplify(pts[: idx + 1], tol)[:-1] + _simplify(pts[idx:], tol)


def _poly(pts: list[Pt], closed: bool = False) -> str:
    pts = _simplify(pts)
    return "M" + "L".join(f"{_number(x)} {_number(y)}" for x, y in pts) + ("Z" if closed else "")


# --- knock-outs -----------------------------------------------------------
Field = Callable[[Pt], float]


def seg_dist(p: Pt, a: Pt, b: Pt) -> float:
    """Distance from p to the segment a-b."""
    vx, vy = b[0] - a[0], b[1] - a[1]
    ll = vx * vx + vy * vy
    t = 0.0 if ll == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / ll))
    return math.dist(p, (a[0] + vx * t, a[1] + vy * t))


def inside(p: Pt, poly: list[Pt]) -> bool:
    """Even-odd point-in-polygon test."""
    hit = False
    for a, b in zip(poly, poly[1:] + poly[:1], strict=True):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            hit = not hit
    return hit


def field(parts: Iterable[str]) -> Field:
    """Distance to a set of paths; closed paths count as solid (0 inside)."""
    segs: list[tuple[Pt, Pt]] = []
    solids: list[list[Pt]] = []
    for d in parts:
        for pts, closed in flatten(d, 0.3):
            segs += list(itertools.pairwise(pts)) or [(pts[0], pts[0])]
            if closed:
                solids.append(pts)

    def dist(p: Pt) -> float:
        if any(inside(p, s) for s in solids):
            return 0.0
        return min(seg_dist(p, a, b) for a, b in segs)

    return dist


def _runs(pts: list[Pt], keep: list[bool]) -> list[list[Pt]]:
    runs, cur = [], []
    for p, k in zip(pts, keep, strict=True):
        if k:
            cur.append(p)
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return [r for r in runs if len(r) > 1 and math.dist(r[0], r[-1]) > 0.3]


def _cut_sub(pts: list[Pt], closed: bool, dist: Field, pad: float) -> list[str]:
    keep = [dist(p) >= pad for p in pts]
    runs = _runs(pts, keep)
    if closed and len(runs) > 1 and keep[0] and keep[-1]:
        runs = [runs[-1] + runs[0], *runs[1:-1]]
    return [_poly(r) for r in runs]


def cut(d: str, dist: Field, pad: float) -> tuple[str, ...] | None:
    """Remove the parts of a stroked path within pad of the field; None if untouched."""
    subs = flatten(d)
    if all(dist(p) >= pad for pts, _ in subs for p in pts):
        return None
    out: list[str] = []
    for pts, closed in subs:
        out += _cut_sub(pts, closed, dist, pad)
    return tuple(out)


def _push(p: Pt, dist: Field, pad: float) -> Pt:
    """Move a point straight away from the field until it sits pad away."""
    d0 = dist(p)
    if d0 >= pad:
        return p
    e = 0.05
    gx = (dist((p[0] + e, p[1])) - dist((p[0] - e, p[1]))) / (2 * e)
    gy = (dist((p[0], p[1] + e)) - dist((p[0], p[1] - e))) / (2 * e)
    norm = math.hypot(gx, gy) or 1.0
    return (p[0] + gx / norm * (pad - d0), p[1] + gy / norm * (pad - d0))


def clip_dot(d: str, dist: Field, pad: float) -> str | None:
    """Trim a solid shape so it keeps pad of clearance; None when emptied."""
    subs = flatten(d, 0.1)
    if all(dist(p) >= pad for pts, _ in subs for p in pts):
        return d
    pts = subs[0][0]
    if math.dist(min(pts), max(pts)) < 3.2:  # a small dot is dropped whole, never nibbled
        return None
    pts = [_push(p, dist, pad) for p in pts]
    area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1], strict=True))) / 2
    return _poly(pts, True) if area > 0.6 else None


def knock(base: Glyph, over: Iterable[str], pad: float = 2.5) -> Glyph:
    """Clear a gap in ``base`` around the paths ``over`` (a badge or slash)."""
    dist = field(over)
    fill, line, dot = [], [], []
    for d in base.fill:
        res = cut(d, dist, pad)
        if res is None:
            fill.append(d)
        else:
            line.extend(res)
    for d in base.line:
        res = cut(d, dist, pad)
        line.extend((d,) if res is None else res)
    for d in base.dot:
        res = clip_dot(d, dist, pad + 0.6)
        if res is not None:
            dot.append(res)
    return Glyph(tuple(fill), tuple(line), tuple(dot))


def _at(pts: list[Pt], lens: list[float], s: float) -> Pt:
    """The point at arc length ``s`` along a flattened path."""
    i = min(max(bisect.bisect_left(lens, s), 1), len(lens) - 1)
    span = lens[i] - lens[i - 1]
    return _lerp(pts[i - 1], pts[i], (s - lens[i - 1]) / span if span else 0.0)


def dashed(d: str, n: int, gap: float = 3.0) -> tuple[str, ...]:
    """Any path as about n dashes of equal length (flattened).

    Each dash starts and ends exactly at its arc length, so every dash is
    the same length and the result does not depend on the last digit of
    the platform's trigonometry.
    """
    out: list[str] = []
    for pts, _ in flatten(d):
        lens = [0.0]
        for a, b in itertools.pairwise(pts):
            lens.append(lens[-1] + math.dist(a, b))
        unit = lens[-1] / n
        for i in range(n):
            lo, hi = i * unit + gap / 2, (i + 1) * unit - gap / 2
            if hi > lo:
                inner = [p for p, s in zip(pts, lens, strict=True) if lo < s < hi]
                out.append(_poly([_at(pts, lens, lo), *inner, _at(pts, lens, hi)]))
    return tuple(out)
