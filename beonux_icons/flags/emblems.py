"""Simplified emblem silhouettes, drawn here for the flag field.

A coat of arms, seal or badge on a flag is reduced to the silhouette that
still reads at 16 to 32 px: its outline shape and its main colours, never
its detail and never text (docs/FLAGS.md lists every flag simplified).
Each function draws one shape, centred on (cx, cy) and `s` units tall.
"""

from __future__ import annotations

import math

from .draw import Parts, band, box, disc, n, path, poly, ring, star

GOLD = "#F2C200"
SEVEN = 7  # the Commonwealth Star and the Southern Cross on the Australian flag have seven points
SEVEN_INNER = 0.44


def shield(c: str, cx: float, cy: float, s: float, w: float | None = None) -> Parts:
    """A heater shield `s` tall: square top, curved to a point at the foot."""
    w = s * 0.8 if w is None else w
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - s / 2, cy + s / 2
    mid = y0 + s * 0.55
    d = (
        f"M{n(x0)} {n(y0)}H{n(x1)}V{n(mid)}"
        f"Q{n(x1)} {n(y1 - s * 0.12)} {n(cx)} {n(y1)}Q{n(x0)} {n(y1 - s * 0.12)} {n(x0)} {n(mid)}Z"
    )
    return path(c, d)


def quartered(cx: float, cy: float, s: float, a: str, b: str) -> Parts:
    """A shield quartered a and b (a in the first and fourth quarters)."""
    w = s * 0.8
    return (
        shield(b, cx, cy, s)
        + box(a, cx - w / 2, cy - s / 2, w / 2, s * 0.45)
        + poly(
            a,
            (cx, cy - s / 2 + s * 0.45),
            (cx + w / 2, cy - s / 2 + s * 0.45),
            (cx + w / 2, cy + s * 0.05),
            (cx, cy + s / 2),
        )
    )


WING = [
    (-0.8, -1.4),
    (-1.6, -4.2),
    (-3.0, -4.9),
    (-4.7, -4.5),
    (-4.0, -3.5),
    (-5.0, -3.0),
    (-4.1, -2.2),
    (-5.0, -1.5),
    (-4.0, -0.9),
    (-4.6, -0.1),
    (-3.4, 0.1),
    (-3.5, 0.9),
    (-1.3, 0.7),
    (-1.1, 2.8),
    (-2.1, 4.7),
    (-0.8, 4.1),
    (0, 4.9),
]


def eagle(c: str, cx: float, cy: float, s: float, heads: int = 1) -> Parts:
    """A displayed eagle: feathered wings raised, a body, a fanned tail, one or two heads."""
    k = s / 10
    left = [(cx + x * k, cy + y * k) for x, y in WING]
    right = [(cx - x * k, cy + y * k) for x, y in reversed(WING[:-1])]
    body = poly(c, *left, *right)
    if heads == 1:
        return body + box(c, cx - 0.5 * k, cy - 2.8 * k, k, 1.6 * k) + disc(c, cx, cy - 3.0 * k, 0.95 * k)
    out = body
    for sign in (-1, 1):
        out += band(c, cx, cy - 1.2 * k, cx + sign * 0.9 * k, cy - 3.0 * k, 0.8 * k)
        out += disc(c, cx + sign * 1.0 * k, cy - 3.3 * k, 0.75 * k)
        out += poly(
            c,
            (cx + sign * 1.5 * k, cy - 3.6 * k),
            (cx + sign * 2.3 * k, cy - 3.2 * k),
            (cx + sign * 1.5 * k, cy - 2.9 * k),
        )
    return out


def leaf(c: str, cx: float, cy: float, s: float) -> Parts:
    """An eleven-point maple leaf with a short stem, `s` tall."""
    k = s / 20
    half = [
        (0, -10),
        (1.6, -7),
        (3, -7.8),
        (2.4, -2.6),
        (5.8, -6.2),
        (6.4, -4.6),
        (9.4, -5.2),
        (8.4, -2),
        (9.6, -1.4),
        (5, 2.4),
        (5.6, 4.2),
        (0.5, 3.4),
        (0.5, 9),
        (0, 9),
    ]
    pts = [(cx + x * k, cy + y * k) for x, y in half]
    pts += [(cx - x * k, cy + y * k) for x, y in reversed(half)]
    return poly(c, *pts)


def wreath(c: str, cx: float, cy: float, r: float, t: float) -> Parts:
    """Two branches curving up from the foot, open at the top."""
    a0, a1 = math.radians(-40), math.radians(220)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    d = f"M{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 1 1 {n(x1)} {n(y1)}"
    return [f'<path fill="none" stroke="{c}" stroke-width="{n(t)}" stroke-linecap="round" d="{d}"/>']


def rays(c: str, cx: float, cy: float, r0: float, r1: float, count: int, t: float, start: float = 0) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """Straight spokes from r0 to r1 (the Ashoka Chakra, a wheel)."""
    out = []
    for i in range(count):
        a = math.radians(start + i * 360 / count)
        ca, sa = math.cos(a), math.sin(a)
        x0, y0, x1, y1 = cx + r0 * ca, cy + r0 * sa, cx + r1 * ca, cy + r1 * sa
        out.append(f'<path stroke="{c}" stroke-width="{n(t)}" d="M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}"/>')
    return out


def wheel(c: str, cx: float, cy: float, r: float, spokes: int) -> Parts:
    """A rim, a hub and spokes."""
    return ring(c, cx, cy, r, r * 0.16) + rays(c, cx, cy, 0, r, spokes, r * 0.07) + disc(c, cx, cy, r * 0.18)


def tree(c: str, cx: float, cy: float, s: float) -> Parts:
    """A conifer (the cedar): three stacked tiers on a trunk."""
    k = s / 10
    out = box(c, cx - 0.5 * k, cy + 3 * k, k, 2 * k)
    for top, base, half in ((-5, -1.5, 2.2), (-2.6, 1.2, 3.5), (-0.2, 3.4, 4.8)):
        out += poly(c, (cx, cy + top * k), (cx + half * k, cy + base * k), (cx - half * k, cy + base * k))
    return out


def palm(c: str, cx: float, cy: float, s: float) -> Parts:
    """A palm: a curved trunk and five fronds."""
    k = s / 10
    trunk = f"M{n(cx - 0.4 * k)} {n(cy + 5 * k)}Q{n(cx + 1.5 * k)} {n(cy)} {n(cx)} {n(cy - 3 * k)}"
    out = [f'<path fill="none" stroke="{c}" stroke-width="{n(0.8 * k)}" d="{trunk}"/>']
    for ang in (200, 235, 270, 305, 340):
        a = math.radians(ang)
        out += band(c, cx, cy - 3 * k, cx + 4 * k * math.cos(a), cy - 3 * k + 3 * k * math.sin(a) + 1.5 * k, 0.9 * k)
    return out


def dragon(c: str, cx: float, cy: float, s: float) -> Parts:
    """A passant dragon: a long body, raised wing, curled tail and head."""
    k = s / 10
    body = [
        (-6, 1),
        (-3, -1),
        (0, -1.2),
        (3, -2),
        (5, -4.5),
        (6.5, -4),
        (5.8, -2.2),
        (4.6, 0),
        (4.6, 3.5),
        (3.6, 3.5),
        (3.4, 1.4),
        (0, 1.6),
        (-2, 3.6),
        (-3, 3.6),
        (-2.6, 1.8),
        (-5, 2.6),
        (-7, 4.6),
        (-6.4, 2),
    ]
    wing = [(-2, -1), (-3.6, -5), (1.6, -4), (0.6, -1.2)]
    return poly(c, *[(cx + x * k, cy + y * k) for x, y in body]) + poly(c, *[(cx + x * k, cy + y * k) for x, y in wing])


def beast(c: str, cx: float, cy: float, s: float) -> Parts:
    """A passant lion or bull: body, four legs, raised head and tail."""
    k = s / 10
    pts = [
        (-5, -1.5),
        (-6.5, -4),
        (-5.6, -4.2),
        (-4, -2),
        (2, -2),
        (3, -4.5),
        (5.4, -4.6),
        (5.8, -2.6),
        (4, -1.4),
        (4, 3.5),
        (3, 3.5),
        (2.8, 0.8),
        (1.6, 0.8),
        (1.6, 3.5),
        (0.6, 3.5),
        (0.4, 0.8),
        (-2.6, 0.8),
        (-2.6, 3.5),
        (-3.6, 3.5),
        (-3.8, 0.8),
        (-4.2, 0.8),
        (-4.2, 3.5),
        (-5.2, 3.5),
        (-5.2, 0),
    ]
    return poly(c, *[(cx + x * k, cy + y * k) for x, y in pts])


def crown(c: str, cx: float, cy: float, s: float) -> Parts:
    """A crown: a band with three points topped by balls."""
    k = s / 10
    pts = [(-5, 4), (5, 4), (5, -2), (2.5, 1), (0, -3), (-2.5, 1), (-5, -2)]
    out = poly(c, *[(cx + x * k, cy + y * k) for x, y in pts])
    for x, y in ((-5, -2.8), (0, -3.8), (5, -2.8)):
        out += disc(c, cx + x * k, cy + y * k, 0.9 * k)
    return out


def seal(fill: str, rim: str, cx: float, cy: float, r: float) -> Parts:
    """A round seal: a disc with a rim."""
    return disc(fill, cx, cy, r) + ring(rim, cx, cy, r * 0.88, r * 0.18)


def southern_cross(c: str, cx: float, cy: float, s: float, k: int = 7, small: bool = True) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """The Southern Cross as on the Australian flag, in a fly `s` units tall."""
    f = s / 24
    r = 1.7 * f
    stars = [(0, -8), (0, 8), (-3.7, -1.6), (4.6, -3.2)]
    out: Parts = []
    for x, y in stars:
        out += star(c, cx + x * f, cy + y * f, r, k, inner=SEVEN_INNER if k == SEVEN else 0.382)
    if small:
        out += star(c, cx + 2.2 * f, cy + 1 * f, 1.0 * f)
    return out


def triangle_up(c: str, cx: float, cy: float, s: float) -> Parts:
    """An upward triangle `s` tall (a mountain, the Philippine and Nepal points)."""
    return poly(c, (cx, cy - s / 2), (cx + s * 0.55, cy + s / 2), (cx - s * 0.55, cy + s / 2))


def script(c: str, cx: float, cy: float, w: float, t: float) -> Parts:
    """A line of calligraphy reduced to an abstract stroke: never letters (Iraq's takbir, Saudi Arabia's shahada)."""
    x0 = cx - w / 2
    step = w / 6
    d = f"M{n(x0)} {n(cy)}" + "".join(f"q{n(step / 2)} {n(-t * 2.4)} {n(step)} 0" for _ in range(6))
    marks = "".join(f"M{n(x0 + step * (i + 0.5))} {n(cy - t * 2.2)}v{n(-t * 1.6)}" for i in range(0, 6, 2))
    return [
        f'<path fill="none" stroke="{c}" stroke-width="{n(t)}" stroke-linecap="round" stroke-linejoin="round" '
        f'd="{d}{marks}"/>'
    ]
