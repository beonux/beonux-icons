"""Pixel fitting (hinting) for Symbols at 16 and 24 px.

A Symbol is drawn once on the 24-unit grid. Scaled to 16 px, a stroke
centred on a whole grid unit lands on a pixel edge and renders as two
half-grey rows instead of one dark one; at 24 px a stroke on a whole
unit does the same. Fitting moves every straight horizontal or vertical
stroke onto a pixel centre at the target size, and every straight solid
edge (the dots) onto a pixel edge. Every other point moves by the shift
of the anchors either side of it, interpolated linearly (as TrueType's
IUP does), so a curve follows the strokes it meets and no two points
cross over.

Data: per axis, a sorted tuple of anchors (grid value, fitted value),
collected from the glyph's straight segments and held only while one
icon is rendered. The stroke weights stay the Design System's.
"""

from __future__ import annotations

import bisect
import math
from collections.abc import Callable, Iterator

from picosvg.svg_types import SVGPath

from .glyphs.base import Glyph, _n

GRID = 24
FITTED = (16, 24)  # px: Symbols drawn at these sizes are fitted
STRAIGHT = 1e-6  # grid units: a segment this close to an axis is straight
MIN_STEM = 0.5  # grid units: shorter straight runs (a flattened curve's steps) are not stems
Anchors = tuple[tuple[float, float], ...]
Field = Callable[[float], float]


def _normal(d: str) -> SVGPath:
    """Absolute commands, explicit lines, arcs as cubics."""
    return SVGPath(d=d).absolute(inplace=False).explicit_lines(inplace=False).arcs_to_cubics(inplace=False)


def _segments(d: str) -> Iterator[tuple[tuple[float, float], tuple[float, float]]]:
    """Straight segments of a path, as (start, end), closing segments included."""
    cur = start = (0.0, 0.0)
    for cmd, args in _normal(d):
        if cmd == "M":
            cur = start = (args[-2], args[-1])
            continue
        end = start if cmd == "Z" else (args[-2], args[-1])
        if cmd in "LZ":
            yield cur, end
        cur = end


def _stems(paths: tuple[str, ...]) -> tuple[set[float], set[float]]:
    """(x of vertical segments, y of horizontal segments) in grid units."""
    xs: set[float] = set()
    ys: set[float] = set()
    for d in paths:
        for (x0, y0), (x1, y1) in _segments(d):
            if abs(x1 - x0) < STRAIGHT and abs(y1 - y0) >= MIN_STEM:
                xs.add(round(x0, 4))
            elif abs(y1 - y0) < STRAIGHT and abs(x1 - x0) >= MIN_STEM:
                ys.add(round(y0, 4))
    return xs, ys


def _axis(paths: tuple[str, ...]) -> float | None:
    """The vertical mirror axis of the drawing, or None when it is not symmetric."""
    pts = {(round(x, 2), round(y, 2)) for d in paths for x, y in points(d)}
    if not pts:
        return None
    c = (min(x for x, _ in pts) + max(x for x, _ in pts)) / 2
    mirrored = {(round(2 * c - x, 2), y) for x, y in pts}
    return c if mirrored == pts else None


def _held(anchors: Anchors, axis: float | None) -> Anchors:
    """Hold a stem on a symmetric drawing's axis where it is the only anchor that
    moves and others stay put either side: snapping it would skew every curve
    between them to one side (a microphone's capsule and cradle), so the drawing
    keeps its symmetry and that one stem is left unfitted. A lone axis stem
    still snaps, as the whole drawing then shifts with it, unskewed. Applied only
    to glyphs hand-tuned with ``held``: elsewhere a crisp stem wins."""
    if axis is None:
        return anchors
    moved = [v for v, f in anchors if abs(f - v) > STRAIGHT]
    if len(moved) != 1 or len(anchors) == 1 or abs(moved[0] - axis) > STRAIGHT:
        return anchors
    return tuple((v, v) for v, _ in anchors)


def _snap(v: float, scale: float, centre: bool) -> float:
    """Nearest pixel centre (strokes) or pixel edge (solid shapes), in grid units."""
    px = v * scale
    return (math.floor(px) + 0.5) / scale if centre else round(px) / scale


def _anchors(centres: set[float], edges: set[float], scale: float) -> Anchors:
    """Sorted anchors. Strokes snap first; a solid edge then stays between the
    strokes either side of it, so no anchor overtakes another."""
    cs = sorted(centres)
    cf = [_snap(v, scale, True) for v in cs]
    out = list(zip(cs, cf, strict=True))
    for v in sorted(edges - centres):
        i = bisect.bisect_left(cs, v)
        lo = cf[i - 1] if i else -math.inf
        hi = cf[i] if i < len(cf) else math.inf
        out.append((v, min(max(_snap(v, scale, False), lo), hi)))
    return tuple(sorted(out))


def _field(anchors: Anchors) -> Field:
    """Shift every value by the shift of its neighbouring anchors, interpolated."""
    if not anchors:
        return lambda v: v
    keys = [a for a, _ in anchors]

    def move(v: float) -> float:
        i = bisect.bisect_left(keys, v)
        if i == 0:
            return v + anchors[0][1] - anchors[0][0]
        if i == len(anchors):
            return v + anchors[-1][1] - anchors[-1][0]
        (a0, f0), (a1, f1) = anchors[i - 1], anchors[i]
        return f0 + (f1 - f0) * (v - a0) / (a1 - a0)

    return move


def fields(glyph: Glyph, size: int) -> tuple[Field, Field]:
    """The (x, y) fields that fit `glyph` to the pixel grid at `size` px."""
    scale = size / GRID
    cx, cy = _stems(glyph.fill + glyph.line)
    ex, ey = _stems(glyph.dot)
    xs = _anchors(cx, ex, scale)
    if glyph.held:
        xs = _held(xs, _axis(glyph.fill + glyph.line + glyph.dot))
    return _field(xs), _field(_anchors(cy, ey, scale))


def points(d: str) -> Iterator[tuple[float, float]]:
    """Every on- and off-curve point of a path."""
    for _, args in _normal(d):
        yield from zip(args[::2], args[1::2], strict=True)


def _apply(d: str, fx: Field, fy: Field) -> str:
    out = []
    for cmd, args in _normal(d):
        moved = [f(v) for f, v in zip((fx, fy) * (len(args) // 2), args, strict=True)]
        out.append(cmd + " ".join(_n(v) for v in moved))
    return "".join(out)


def fitted(glyph: Glyph, size: int) -> Glyph:
    """`glyph` fitted to the pixel grid at `size` px; unchanged at other sizes
    and when it has no straight stem to fit."""
    if size not in FITTED or not any(_stems(glyph.fill + glyph.line) + _stems(glyph.dot)):
        return glyph
    fx, fy = fields(glyph, size)

    def move(paths: tuple[str, ...]) -> tuple[str, ...]:
        return tuple(_apply(d, fx, fy) for d in paths)

    return Glyph(move(glyph.fill), move(glyph.line), move(glyph.dot), held=glyph.held)


def carried(glyph: Glyph, size: int, paths: tuple[str, ...]) -> tuple[str, ...]:
    """`paths` moved with `glyph` as it is fitted at `size` px (a duotone's tone
    follows the strokes it sits under); unchanged where `glyph` is not fitted."""
    if size not in FITTED or not any(_stems(glyph.fill + glyph.line) + _stems(glyph.dot)):
        return paths
    fx, fy = fields(glyph, size)
    return tuple(_apply(d, fx, fy) for d in paths)
