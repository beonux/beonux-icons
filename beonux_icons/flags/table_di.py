"""Flags D to I, each from its construction sheet, composed in the circle (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import blue_ensign, union
from .draw import (
    H,
    W,
    band,
    box,
    canton,
    crescent,
    disc,
    field,
    hoist_triangle,
    hs,
    poly,
    star,
    stars_ring,
    turn,
    vs,
)
from .golden import SECTION, C, R, place, position

WH, BK = "#FFFFFF", "#000000"
U = 20  # an emblem's box: drawn centred on (0, 0), 20 units across (golden.place)
INSCRIBED = R - R / math.sqrt(2)  # the margin of the square inscribed in the circle


def nordic(ground: str, *crosses: tuple[str, float]) -> list[str]:
    """A Nordic cross: its upright on the golden section of the diameter, bands outer to inner."""
    out = field(ground)
    for c, t in crosses:
        out += box(c, SECTION - t / 2, 0, t, H) + box(c, 0, C - t / 2, W, t)
    return out


def _dj():
    out = hs("#6AB2E7", "#12AD2B") + hoist_triangle(WH, C)
    return out + place(star("#D7141A", 0, 0, 10), -2, 0, 3)


def _dm():
    green, yel, red = "#006B3F", "#FCD116", "#D41C30"
    t = 1.6
    out = field(green)
    for i, c in enumerate((yel, BK, WH)):
        out += box(c, C - 1.5 * t + i * t, 0, t, H) + box(c, 0, C - 1.5 * t + i * t, W, t)
    emblem = disc(red, 0, 0, 10) + stars_ring("#00A651", 0, 0, 7.8, 10, 1.6)
    emblem += poly("#7A2E8E", (-3.0, 6.0), (-2.6, -2.6), (0.2, -5.8), (3.2, -4.2), (1.6, -1.8), (2.2, 6.0))
    emblem += poly("#00A651", (-2.0, 4.4), (-1.2, -1.6), (1.2, 4.6))
    return out + place(emblem, 0, 0, 2)


def _do():
    blue, red = "#002D62", "#CE1126"
    t = 3.6
    a, b = C - t / 2, C + t / 2
    out = field(WH) + box(blue, 0, 0, a, a) + box(red, b, 0, W, a)
    out += box(red, 0, b, a, H) + box(blue, b, b, W, H)
    arms = e.shield(blue, 0, 0, U) + box(red, -8, 0.4, 16, 4.4) + box(WH, -1.2, -10, 2.4, 20)
    return out + place(arms, 0, 0, 3)


def _dz():
    green, red = "#006233", "#D21034"
    emblem = crescent(red, -1.4, 0, 9.6, 2.6, 7.8) + star(red, 4.6, 0, 3.8, rot=-18)
    return vs(green, WH) + place(emblem, 0, 0, 1)


def _ec():
    arms = e.seal("#0072CE", "#FFD100", 0, 2.6, 6.2) + e.eagle("#5C4A2E", 0, -5.6, 8.6)
    return hs("#FFD100", "#0072CE", "#EF3340", w=(2, 1, 1)) + place(arms, 0, 0, 1)


def _eh():
    red, green = "#C4111B", "#007A3D"
    out = hs(BK, WH, green) + hoist_triangle(red, SECTION)
    emblem = crescent(red, -1.6, 0, 8.4, 2.6, 7.0) + star(red, 4.0, 0, 4.0)
    return out + place(emblem, 0, 0, 2)


def _er():
    red, green, blue, gold = "#EA0437", "#4CA243", "#418FDE", "#FFC726"
    out = hs(green, blue) + poly(red, (0, 0), (W, C), (0, H))
    emblem = e.wreath(gold, 0, 0, 8.4, 1.8) + box(gold, -0.9, -6.6, 1.8, 14.4)
    return out + place(emblem, -2, 0, 2)


def _es():
    red, yel, silver = "#AA151B", "#F1BF00", "#C0C0C0"
    arms = box(silver, -9.6, -2.4, 2.4, 11) + box(silver, 7.2, -2.4, 2.4, 11)
    arms += e.shield(red, 0, 2.2, 15.6) + e.quartered(0, 2.4, 12.4, yel, red) + e.crown(red, 0, -7.4, 8)
    return hs(red, yel, red, w=(1, 2, 1)) + place(arms, -1, 0, 2)


def _pentagram(r: float) -> str:
    return " ".join(
        f"{r * math.cos(math.radians(-90 + i * 144)):.2f},{r * math.sin(math.radians(-90 + i * 144)):.2f}"
        for i in range(5)
    )


def _et():
    yel = "#FCDD09"
    emblem = [
        *disc("#0F47AF", 0, 0, 10),
        f'<polygon fill="none" stroke="{yel}" stroke-width="1.3" stroke-linejoin="round" points="{_pentagram(6.4)}"/>',
    ]
    return hs("#078930", yel, "#DA121A") + place(emblem, 0, 0, 1)


def _fj():
    red = "#CE1126"
    badge = e.shield(WH, 0, 0, U) + box(red, -8, -10, 16, 4.6) + box(red, -1.2, -5.4, 2.4, 13)
    badge += box(red, -8, 0.4, 16, 2.4)
    return field("#68BFE5") + canton(union()) + place(badge, 2, 0, 2)


def _fk():
    badge = e.shield("#3A75C4", 0, 0, U) + box(WH, -7, 2.8, 14, 1.6) + box(WH, -6, 5.8, 12, 1.6)
    badge += poly(WH, (-4.4, 0.8), (5.0, 0.8), (0, -7.6))
    return blue_ensign(place(badge, 2, 0, 2))


def _fm():
    stars = [s for dx, dy in ((0, -7), (-7, 0), (7, 0), (0, 7)) for s in star(WH, dx, dy, 3.0)]
    return field("#75B2DD") + place(stars, 0, 0, 1)


def _gd():
    red, yel, green = "#CE1126", "#FCD116", "#007A5E"
    b = INSCRIBED
    x0, y0, x1, y1 = b, b, W - b, H - b
    out = field(red)
    out += poly(yel, (x0, y0), (x1, y0), (C, C)) + poly(yel, (x0, y1), (x1, y1), (C, C))
    out += poly(green, (x0, y0), (C, C), (x0, y1)) + poly(green, (x1, y0), (C, C), (x1, y1))
    for dx in (-3.6, 0, 3.6):
        out += star(yel, C + dx, b / 2 + 0.1, 1.1) + star(yel, C + dx, H - b / 2 - 0.1, 1.1)
    out += place(disc(red, 0, 0, 10) + star(yel, 0, 0, 8.4), 0, 0, 3)
    return out + place(e.leaf("#E38C0B", 0, 0, U), -2, 0, 3)


def _ge():
    red = "#FF0000"
    out = field(WH) + box(red, C - 2, 0, 4, H) + box(red, 0, C - 2, W, 4)
    small = box(red, -1.8, -10, 3.6, 20) + box(red, -10, -1.8, 20, 3.6)
    for i in (-2, 2):
        for j in (-2, 2):
            out += place(small, i, j, 3)
    return out


def _gg():
    red, gold = "#E8112D", "#F9DD16"
    out = field(WH) + box(red, C - 2.2, 0, 4.4, H) + box(red, 0, C - 2.2, W, 4.4)
    return out + place(box(gold, -1.2, -10, 2.4, 20) + box(gold, -10, -1.2, 20, 2.4), 0, 0, 1)


def _gi():
    red, gold = "#DA000C", "#F8D80F"
    castle = box(red, -7, -3.6, 14, 6) + box(red, -8.6, -8, 4.4, 5) + box(red, 4.2, -8, 4.4, 5)
    castle += box(red, -2.4, -9.8, 4.8, 7) + box(BK, -1.4, -0.6, 2.8, 3)
    castle += box(gold, -0.8, 2.4, 1.6, 5.2) + disc(gold, 0, 8.2, 1.8) + disc(red, 0, 8.2, 0.8)
    return hs(WH, red, w=(2, 1)) + place(castle, 0, 0, 1)


def _gl():
    red = "#C8102E"
    halves = [
        f'<path fill="{red}" d="M-10 0A10 10 0 0 1 10 0Z"/>',
        f'<path fill="{WH}" d="M-10 0A10 10 0 0 0 10 0Z"/>',
    ]
    return hs(WH, red) + place(halves, -1, 0, 1)


def _gq():
    gold = "#F2C200"
    out = hs("#3E9A00", WH, "#E32118") + hoist_triangle("#0073CE", position(-3))
    arms = e.shield("#C0C0C0", 0, 2, 16) + e.tree("#3E9A00", 0, 2.4, 11)
    arms += [s for i in range(6) for s in star(gold, -7.5 + i * 3, -8.4, 1.3)]
    return out + place(arms, 0, 0, 2)


def _gr():
    blue = "#0D5EAF"
    out = hs(*([blue, WH] * 4 + [blue]))
    ch = H * 5 / 9
    t = H / 9
    return out + box(blue, 0, 0, ch, ch) + box(WH, ch / 2 - t / 2, 0, t, ch) + box(WH, 0, ch / 2 - t / 2, ch, t)


def _gs():
    badge = e.shield("#6ABCEB", 0, 0, U) + poly("#D52B1E", (-8, -10), (8, -10), (0, -4))
    badge += e.beast("#F2C200", 0, 2.6, 13)
    return blue_ensign(place(badge, 2, 0, 2))


def _gt():
    sky, green = "#4997D0", "#4A8D2E"
    emblem = e.wreath(green, 0, 0, 8.4, 1.8)
    emblem += band("#9E9E9E", -5.6, 5.6, 5.6, -5.6, 1.4) + band("#9E9E9E", -5.6, -5.6, 5.6, 5.6, 1.4)
    emblem += box("#F3E6B9", -4.6, -1.4, 9.2, 2.8)
    emblem += disc("#3A8E3A", 1.4, -5.2, 1.6) + poly("#3A8E3A", (0, -4.6), (2.8, -4.4), (1.8, -1.6), (-4.4, 4.4))
    return vs(sky, WH, sky) + place(emblem, 0, 0, 2)


def _gu():
    navy, red = "#00297B", "#C62139"
    out = field(red) + disc(navy, C, C, R - 1.6)
    seal = [f'<ellipse fill="#6BB6E8" stroke="{red}" stroke-width="1" cx="0" cy="0" rx="6" ry="9.4"/>']
    seal += box("#F2C200", -5.4, 3.6, 10.8, 2.2) + e.palm("#0A7A3A", 0, -0.6, 10)
    return out + place(seal, 0, 0, 1)


def _gw():
    out = hs("#FCD116", "#009E49") + box("#CE1126", 0, 0, SECTION, H)
    return out + place(star(BK, 0, 0, 10), -3, 0, 3)


def _gy():
    green, red, yel = "#009E49", "#CE1126", "#FCD116"
    out = field(green) + poly(WH, (0, 0), (W, C), (0, H)) + poly(yel, (0, 1.4), (W - 2.6, C), (0, H - 1.4))
    return out + poly(BK, (0, 0), (C, C), (0, H)) + poly(red, (0, 1.6), (C - 2.6, C), (0, H - 1.6))


def _hk():
    red = "#DE2910"
    petal = [f'<path fill="{WH}" d="M0 0C-4.4 -2.4 -3.2 -9.2 0.8 -9.9C-1 -7 2 -3.6 0 0Z"/>', *star(red, -0.5, -6, 0.9)]
    flower = []
    for i in range(5):
        flower += turn(petal, i * 72 + 8, 0, 0)
    return field(red) + place(flower, 0, 0, 1)


def _hn():
    blue = "#0073CF"
    stars = [s for dx, dy in ((0, 0), (-7, -3), (-7, 3), (7, -3), (7, 3)) for s in star(blue, dx, dy, 2.2)]
    return hs(blue, WH, blue) + place(stars, 0, 0, 1)


def _hr():
    red, blue = "#FF0000", "#171796"
    s = 2.6
    arms = e.shield(WH, 0, 2.2, 15.6, 13.4)
    for i in range(5):
        for j in range(5):
            if (i + j) % 2 == 0:
                arms += box(red, -6.5 + i * s, -4.0 + j * s, s, s)
        arms += box("#0093DD" if i % 2 else blue, -6.5 + i * s, -9.8, s, 4.6)
    return hs(red, WH, blue) + place(arms, 0, 0, 1)


def _ht():
    green = "#016A16"
    panel = box(WH, -10, -7.6, 20, 15.2) + e.palm(green, 0, -0.8, 12) + box(green, -7, 4.6, 14, 1.8)
    return hs("#00209F", "#D21034") + place(panel, 0, 0, 2)


def _il():
    blue = "#0038B8"
    out = field(WH) + box(blue, 0, position(-3) - 1.6, W, 3.2) + box(blue, 0, position(3) - 1.6, W, 3.2)
    shield = []
    for rot in (0, 180):
        pts = [(8.6 * math.cos(math.radians(a + rot)), 8.6 * math.sin(math.radians(a + rot))) for a in (-90, 30, 150)]
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        shield.append(f'<polygon fill="none" stroke="{blue}" stroke-width="2" points="{coords}"/>')
    return out + place(shield, 0, 0, 2)


def _im():
    leg = [
        f'<path fill="none" stroke="{WH}" stroke-width="2.6" stroke-linejoin="round" d="M0 0L0 -7.2L4.2 -9.2"/>',
        '<path fill="none" stroke="#F2C200" stroke-width="2.6" d="M3.4 -8.8L5.2 -9.7"/>',
    ]
    legs = []
    for i in range(3):
        legs += turn(leg, i * 120 + 10, 0, 0)
    return field("#CF142B") + place(legs, 0, 0, 1)


def _io():
    blue = "#000080"
    out = field(WH)
    wave = "".join("q1 -1 2 0t2 0" for _ in range(6))
    for i in range(5):
        out.append(f'<path fill="none" stroke="{blue}" stroke-width="0.9" d="M0 {12.6 + i * 2.2}{wave}"/>')
    for i in range(3):
        out.append(f'<path fill="none" stroke="{blue}" stroke-width="0.9" d="M11 {2.6 + i * 2.6}{wave}"/>')
    out += canton(union())
    emblem = e.palm("#118B2C", 0, 1.6, 15) + e.crown("#F2C200", 0, -7.2, 6)
    return out + place(emblem, 2, 0, 2)


def _ir():
    red = "#DA0000"
    emblem = crescent(red, -2, 0, 6.4, -2.4, 5.9) + crescent(red, 2, 0, 6.4, 2.4, 5.9)
    emblem += box(red, -0.8, -6.8, 1.6, 13.6) + poly(red, (-2, -6.8), (2, -6.8), (0, -9.6))
    return hs("#239F40", WH, red) + place(emblem, 0, 0, 2)


FLAGS = {
    "de": lambda: hs(BK, "#DD0000", "#FFCE00"),
    "dj": _dj,
    "dk": lambda: nordic("#C8102E", (WH, H * 4 / 28)),
    "dm": _dm,
    "do": _do,
    "dz": _dz,
    "ec": _ec,
    "ee": lambda: hs("#0072CE", BK, WH),
    "eg": lambda: hs("#CE1126", WH, BK) + place(e.eagle("#C09300", 0, 0, U), 0, 0, 2),
    "eh": _eh,
    "er": _er,
    "es": _es,
    "et": _et,
    "fi": lambda: nordic(WH, ("#002F6C", H * 3 / 11)),
    "fj": _fj,
    "fk": _fk,
    "fm": _fm,
    "fo": lambda: nordic(WH, ("#0065BD", H * 4 / 16), ("#EF303E", H * 2 / 16)),
    "fr": lambda: vs("#0055A4", WH, "#EF4135"),
    "ga": lambda: hs("#009E60", "#FCD116", "#3A75C4"),
    "gb": union,
    "gd": _gd,
    "ge": _ge,
    "gg": _gg,
    "gh": lambda: hs("#CE1126", "#FCD116", "#006B3F") + place(star(BK, 0, 0, 10), 0, 0, 3),
    "gi": _gi,
    "gl": _gl,
    "gm": lambda: hs("#CE1126", WH, "#0C1C8C", WH, "#3A7728", w=(6, 1, 4, 1, 6)),
    "gn": lambda: vs("#CE1126", "#FCD116", "#009460"),
    "gq": _gq,
    "gr": _gr,
    "gs": _gs,
    "gt": _gt,
    "gu": _gu,
    "gw": _gw,
    "gy": _gy,
    "hk": _hk,
    "hn": _hn,
    "hr": _hr,
    "ht": _ht,
    "hu": lambda: hs("#CE2939", WH, "#477050"),
    "id": lambda: hs("#FF0000", WH),
    "ie": lambda: vs("#169B62", WH, "#FF883E"),
    "il": _il,
    "im": _im,
    "in": lambda: hs("#FF9933", WH, "#138808") + place(e.wheel("#000080", 0, 0, 9.2, 24), 0, 0, 3),
    "io": _io,
    "iq": lambda: hs("#CE1126", WH, BK) + place(e.script("#007A3D", 0, 1.6, 18, 1.6), 0, 0, 1),
    "ir": _ir,
    "is": lambda: nordic("#02529C", (WH, H * 4 / 18), ("#DC1E35", H * 2 / 18)),
    "it": lambda: vs("#009246", WH, "#CE2B37"),
}
