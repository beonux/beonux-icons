"""Simplified emblem silhouettes, drawn here for the flag field.

A coat of arms, seal or badge on a flag is reduced to the silhouette that
still reads at 16 to 32 px: its outline shape and its main colours, never
its detail and never text (docs/FLAGS.md lists every flag simplified).
Each function draws one shape, centred on (cx, cy) and `s` units tall.
"""

from __future__ import annotations

import math

from .draw import Parts, band, box, disc, number, path, poly, ring, star

GOLD = "#F2C200"
SEVEN = 7  # the Commonwealth Star and the Southern Cross on the Australian flag have seven points
SEVEN_INNER = 0.44


def shield(c: str, cx: float, cy: float, s: float, w: float | None = None) -> Parts:
    """A heater shield `s` tall: square top, curved to a point at the foot."""
    w = s * 0.8 if w is None else w
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - s / 2, cy + s / 2
    mid = y0 + s * 0.55
    d = (
        f"M{number(x0)} {number(y0)}H{number(x1)}V{number(mid)}"
        f"Q{number(x1)} {number(y1 - s * 0.12)} {number(cx)} {number(y1)}"
        f"Q{number(x0)} {number(y1 - s * 0.12)} {number(x0)} {number(mid)}Z"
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


def _wing() -> list[tuple[float, float]]:
    """The left wing of a displayed eagle in a 20-unit box: raised, four primaries hanging from its outer edge."""
    top, foot, tip = (-6.6, -9.6), (-4.6, 1.2), (-3.6, 2.2)
    pts = [(-1.4, -3.6), top]
    for i in range(4):
        x0, y0 = top[0] + (foot[0] - top[0]) * i / 4, top[1] + (foot[1] - top[1]) * i / 4
        sc = 1 - 0.18 * i
        pts.append((x0 + tip[0] * sc, y0 + tip[1] * sc + (foot[1] - top[1]) / 4 * 0.55))
        pts.append((top[0] + (foot[0] - top[0]) * (i + 1) / 4, top[1] + (foot[1] - top[1]) * (i + 1) / 4))
    return [*pts, (-2.0, 1.8), (-2.6, 4.6), (-4.4, 8.8), (-1.6, 7.8), (0, 9.8)]


WING = _wing()


def eagle(c: str, cx: float, cy: float, s: float, heads: int = 1) -> Parts:
    """A displayed eagle `s` tall: wings raised, a body, a fanned tail, one or two heads facing out."""
    k = s / 20

    def at(*pts: tuple[float, float]) -> list[tuple[float, float]]:
        return [(cx + x * k, cy + y * k) for x, y in pts]

    left = at(*WING)
    right = at(*[(-x, y) for x, y in reversed(WING[:-1])])
    out = poly(c, *left, *right)
    if heads == 1:
        out += poly(c, *at((-1.8, -3.2), (-1.2, -6.2), (1.4, -6.2), (1.8, -3.2)))
        return out + disc(c, cx, cy - 6.6 * k, 2 * k) + poly(c, *at((-1.4, -7.8), (-4.4, -6.4), (-1.2, -5.4)))
    for sign in (-1, 1):
        out += poly(c, *at((0, -2.4), (sign * 1.0, -2.6), (sign * 3.0, -5.6), (sign * 1.4, -6.4), (0, -4.2)))
        out += disc(c, cx + sign * 2.4 * k, cy - 6.8 * k, 1.8 * k)
        out += poly(c, *at((sign * 3.6, -7.8), (sign * 6.0, -7.0), (sign * 3.8, -6.0)))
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
    d = f"M{number(x0)} {number(y0)}A{number(r)} {number(r)} 0 1 1 {number(x1)} {number(y1)}"
    return [f'<path fill="none" stroke="{c}" stroke-width="{number(t)}" stroke-linecap="round" d="{d}"/>']


def rays(c: str, cx: float, cy: float, r0: float, r1: float, count: int, t: float, start: float = 0) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """Straight spokes from r0 to r1 (the Ashoka Chakra, a wheel)."""
    out = []
    for i in range(count):
        a = math.radians(start + i * 360 / count)
        ca, sa = math.cos(a), math.sin(a)
        x0, y0, x1, y1 = cx + r0 * ca, cy + r0 * sa, cx + r1 * ca, cy + r1 * sa
        line = f"M{number(x0)} {number(y0)}L{number(x1)} {number(y1)}"
        out.append(f'<path stroke="{c}" stroke-width="{number(t)}" d="{line}"/>')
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
    trunk = f"M{number(cx - 0.4 * k)} {number(cy + 5 * k)}"
    trunk += f"Q{number(cx + 1.5 * k)} {number(cy)} {number(cx)} {number(cy - 3 * k)}"
    out = [f'<path fill="none" stroke="{c}" stroke-width="{number(0.8 * k)}" d="{trunk}"/>']
    for ang in (200, 235, 270, 305, 340):
        a = math.radians(ang)
        out += band(c, cx, cy - 3 * k, cx + 4 * k * math.cos(a), cy - 3 * k + 3 * k * math.sin(a) + 1.5 * k, 0.9 * k)
    return out


def druk(c: str, cx: float, cy: float, s: float) -> Parts:
    """Bhutan's Druk, `s` long: a serpentine body with a spined back, clawed legs, a maned head facing the fly."""
    k = s / 20

    def at(*pts: tuple[float, float]) -> list[tuple[float, float]]:
        return [(cx + x * k, cy + y * k) for x, y in pts]

    def point(x: float, y: float) -> str:
        return f"{number(cx + x * k)} {number(cy + y * k)}"

    body = f"M{point(-8.6, 3.6)}C{point(-5, -1.6)} {point(-1.6, 5.4)} {point(2.2, 0.6)}"
    body += f"S{point(5.4, -3.4)} {point(6.6, -4.4)}"
    out = [
        f'<path fill="none" stroke="{c}" stroke-width="{number(3.4 * k)}" stroke-linecap="round" '
        f'stroke-linejoin="round" d="{body}"/>'
    ]
    for x, y in ((-6.2, -0.2), (-3.6, 0.6), (-0.4, 1.0), (2.6, -2.4), (4.6, -4.2)):
        out += poly(c, *at((x - 1, y + 0.8), (x - 0.2, y - 1.8), (x + 1, y + 0.4)))
    for x0, y0, x1, y1 in (
        (-6.4, 2.4, -7.8, 6.4),
        (-3.4, 2.6, -2.8, 6.4),
        (0.6, 2.6, -0.2, 6.6),
        (3.6, -0.4, 5.6, 3.4),
    ):
        out.append(
            f'<path fill="none" stroke="{c}" stroke-width="{number(1.4 * k)}" stroke-linecap="round" '
            f'd="M{point(x0, y0)}L{point(x1, y1)}"/>'
        )
        out += poly(c, *at((x1 - 1.2, y1 + 0.2), (x1 + 1.4, y1 - 0.6), (x1 + 0.2, y1 + 1.2)))
    out += poly(c, *at((5.6, -6.6), (9.8, -6.8), (7.8, -5.2), (10, -3.8), (6.6, -3), (5.4, -4.4)))
    out += poly(c, *at((6, -6.4), (4.4, -9.6), (7.4, -6.8))) + poly(c, *at((5.4, -5.8), (2.8, -8.2), (5.6, -4.6)))
    return out + poly(c, *at((-8, 2.2), (-10, 0.8), (-9.2, 3.4), (-10, 5.6), (-8, 4.6)))


def dragon(c: str, cx: float, cy: float, s: float) -> Parts:
    """A heraldic dragon passant `s` long, facing the hoist: raised wing, horned head, four legs, barbed tail."""
    k = s / 20

    def at(*pts: tuple[float, float]) -> list[tuple[float, float]]:
        return [(cx + x * k, cy + y * k) for x, y in pts]

    def line(d: list[tuple[float, float]], w: float) -> str:
        pts = "L".join(f"{number(x)} {number(y)}" for x, y in at(*d))
        return (
            f'<path fill="none" stroke="{c}" stroke-width="{number(w * k)}" stroke-linecap="round" '
            f'stroke-linejoin="round" d="M{pts}"/>'
        )

    out = poly(c, *at((-4.6, -0.6), (0, -1.4), (4.6, -0.4), (5.4, 1.6), (4.2, 3), (0, 3.4), (-4.4, 2.8), (-5.4, 1)))
    out.append(line([(-3.6, 0.6), (-5.4, -2), (-6.4, -5.6)], 2.8))
    out += poly(c, *at((-7.6, -7.4), (-5.2, -7), (-5, -4.8), (-7, -4.6), (-9.8, -4.8), (-7.8, -5.6), (-9.6, -6.4)))
    out += poly(c, *at((-6.2, -7.2), (-5, -9.2), (-5.2, -6.8)))
    wing = ((-2.6, -0.6), (-4.6, -6.6), (-3.4, -9.6), (-1.4, -7.6), (0.4, -9.8), (1.6, -7.2), (3.8, -9))
    out += poly(c, *at(*wing, (3.6, -5.6), (5.2, -5.4), (2.6, -0.8)))
    for x0, x1 in ((-3.4, -4.0), (-1.6, -1.0), (2.0, 1.4), (3.8, 4.4)):
        out.append(line([(x0, 2.4), (x1, 5.4), (x1 - 1.6, 5.8)], 1.6))
    out.append(line([(4.6, 1), (7.2, 2.2), (8.2, 5), (9.2, 4.2), (8.4, 1.6)], 1.4))
    return out + poly(c, *at((7.2, 0.6), (9.6, -0.4), (8.8, 2.2)))


def beast(c: str, cx: float, cy: float, s: float) -> Parts:
    """A lion passant `s` long, facing the hoist: a body, a maned head, four legs and a tufted tail."""
    k = s / 20

    def at(*pts: tuple[float, float]) -> list[tuple[float, float]]:
        return [(cx + x * k, cy + y * k) for x, y in pts]

    out = poly(c, *at((-6.4, -3.4), (4.4, -2.2), (6, -0.4), (5.2, 2.6), (-5.6, 2.6), (-7.2, 0)))
    out += disc(c, cx - 6.2 * k, cy - 4 * k, 3 * k) + poly(c, *at((-8.6, -4.6), (-10, -3), (-8.4, -2)))
    for x in (-5.6, -3.0, 1.8, 4.2):
        out += box(c, cx + x * k, cy + 1 * k, 1.6 * k, 5.6 * k) + box(
            c, cx + (x - 0.8) * k, cy + 5.6 * k, 2.4 * k, 1 * k
        )
    tail = f"M{number(cx + 5.4 * k)} {number(cy - 1 * k)}"
    tail += f"Q{number(cx + 9.6 * k)} {number(cy - 1.4 * k)} {number(cx + 8.4 * k)} {number(cy - 6.4 * k)}"
    out.append(f'<path fill="none" stroke="{c}" stroke-width="{number(1.2 * k)}" stroke-linecap="round" d="{tail}"/>')
    return out + disc(c, cx + 8.2 * k, cy - 6.8 * k, 1.4 * k)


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


def script(c: str, cx: float, cy: float, w: float, t: float) -> Parts:
    """A line of calligraphy reduced to an abstract stroke: never letters (Iraq's takbir, Saudi Arabia's shahada).

    A shallow wave, four uprights of unequal height rising from it, and a
    long sweep beneath that turns up at the start: the rhythm of a line of
    script without any letter in it.
    """
    x0 = cx - w / 2
    step = w / 6
    wave = f"q{number(step / 2)} {number(-t * 1.1)} {number(step)} 0"
    d = f"M{number(x0)} {number(cy)}" + wave * 6
    ups = "".join(
        f"M{number(x0 + step * f)} {number(cy - t * 0.4)}v{number(-t * h)}"
        for f, h in ((1.0, 2.6), (2.6, 3.4), (3.6, 2.2), (5.0, 3.0))
    )
    sweep = f"M{number(x0 + step * 0.4)} {number(cy + t * 0.4)}"
    sweep += f"q{number(-step * 0.2)} {number(t * 1.6)} {number(step)} {number(t * 1.6)}H{number(x0 + w)}"
    return [
        f'<path fill="none" stroke="{c}" stroke-width="{number(t)}" stroke-linecap="round" stroke-linejoin="round" '
        f'd="{d}{ups}{sweep}"/>'
    ]
