"""Flags D to I, each from its construction sheet (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import FLY_X, FLY_Y, blue_ensign, union
from .draw import (
    H,
    W,
    box,
    canton,
    crescent,
    disc,
    field,
    hoist_triangle,
    hs,
    poly,
    ring,
    star,
    stars_ring,
    sun,
    turn,
    vs,
)

WH, BK = "#FFFFFF", "#000000"


def nordic(ground: str, x: float, *crosses: tuple[str, float]) -> list[str]:
    """A Nordic cross: its upright centred at x (a fraction of the length), bands outer to inner."""
    out = field(ground)
    for c, t in crosses:
        out += box(c, W * x - t / 2, 0, t, H) + box(c, 0, H / 2 - t / 2, W, t)
    return out


def _dj():
    out = hs("#6AB2E7", "#12AD2B") + hoist_triangle(WH, W * 0.577)
    return out + star("#D7141A", W * 0.18, H / 2, 2.8)


def _dm():
    green, yel, red = "#006B3F", "#FCD116", "#D41C30"
    t = H / 16
    out = field(green)
    for i, c in enumerate((yel, BK, WH)):
        out += box(c, W / 2 - 1.5 * t + i * t, 0, t, H) + box(c, 0, H / 2 - 1.5 * t + i * t, W, t)
    out += disc(red, W / 2, H / 2, 5.6) + stars_ring("#00A651", W / 2, H / 2, 4.3, 10, 0.75)
    return out + poly(
        "#7A2E8E",
        (W / 2 - 1.2, H / 2 + 2),
        (W / 2 - 0.4, H / 2 - 2.6),
        (W / 2 + 1.2, H / 2 - 1.6),
        (W / 2 + 0.6, H / 2 + 2.2),
    )


def _do():
    blue, red = "#002D62", "#CE1126"
    t = H / 6
    out = field(WH)
    out += box(blue, 0, 0, W / 2 - t / 2, H / 2 - t / 2) + box(red, W / 2 + t / 2, 0, W, H / 2 - t / 2)
    out += box(red, 0, H / 2 + t / 2, W / 2 - t / 2, H) + box(blue, W / 2 + t / 2, H / 2 + t / 2, W, H)
    return out + e.shield(blue, W / 2, H / 2, 3.4) + box(red, W / 2 - 1.36, H / 2 + 0.1, 2.72, 1.1)


def _dz():
    green, red = "#006233", "#D21034"
    out = vs(green, WH) + crescent(red, W / 2, H / 2, 6.0, 1.6, 4.9)
    return out + star(red, W / 2 + 2.4, H / 2, 2.6, rot=-18)


def _ec():
    out = hs("#FFD100", "#0072CE", "#EF3340", w=(2, 1, 1))
    out += e.seal("#0072CE", "#FFD100", W / 2, H / 2, 4.2)
    return out + e.eagle("#5C4A2E", W / 2, H / 2 - 4.6, 5.6)


def _eg():
    return hs("#CE1126", WH, BK) + e.eagle("#C09300", W / 2, H / 2, 6.6)


def _eh():
    red, green = "#C4111B", "#007A3D"
    out = hs(BK, WH, green) + hoist_triangle(red, W / 3)
    return out + crescent(red, W / 2, H / 2, 3.2, 1.0, 2.7) + star(red, W / 2 + 1.4, H / 2, 1.6)


def _er():
    red, green, blue, gold = "#EA0437", "#4CA243", "#418FDE", "#FFC726"
    out = poly(green, (0, 0), (W, 0), (W, H / 2), (0, 0)) + poly(blue, (0, H), (W, H), (W, H / 2))
    out = hs(green, blue) + poly(red, (0, 0), (W, H / 2), (0, H))
    return out + e.wreath(gold, W * 0.22, H / 2, 4.2, 0.9) + box(gold, W * 0.22 - 0.4, H / 2 - 3, 0.8, 6.4)


def _es():
    red, yel = "#AA151B", "#F1BF00"
    cx, cy = H / 2 * 32 / 36, H / 2
    out = hs(red, yel, red, w=(1, 2, 1))
    out += box("#C0C0C0", cx - 4.2, cy - 2, 1.1, 5.6) + box("#C0C0C0", cx + 3.1, cy - 2, 1.1, 5.6)
    out += e.quartered(cx, cy + 0.6, 6.6, red, yel)
    return out + e.crown(red, cx, cy - 4.0, 2.4)


def _et():
    out = hs("#078930", "#FCDD09", "#DA121A") + disc("#0F47AF", W / 2, H / 2, 5.2)
    out.append(
        f'<polygon fill="none" stroke="#FCDD09" stroke-width="0.6" stroke-linejoin="round" '
        f'points="{_pentagram(W / 2, H / 2, 3.6)}"/>'
    )
    return out


def _pentagram(cx: float, cy: float, r: float) -> str:
    pts = []
    for i in range(5):
        a = math.radians(-90 + i * 144)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    return " ".join(pts)


def _fj():
    sky = "#68BFE5"
    badge = e.shield(WH, FLY_X, FLY_Y + 1, 9.4) + box("#CE1126", FLY_X - 3.76, FLY_Y - 3.7, 7.52, 2.2)
    badge += box("#CE1126", FLY_X - 0.5, FLY_Y - 1.5, 1, 7) + box("#CE1126", FLY_X - 3.6, FLY_Y + 0.6, 7.2, 1)
    return field(sky) + canton(union()) + badge


def _fk():
    badge = e.shield("#3A75C4", FLY_X, FLY_Y + 0.6, 9.4) + box(WH, FLY_X - 3.4, FLY_Y + 1.6, 6.8, 0.8)
    badge += box(WH, FLY_X - 3, FLY_Y + 3.2, 6, 0.8) + poly(
        WH, (FLY_X - 2, FLY_Y), (FLY_X + 2.4, FLY_Y), (FLY_X, FLY_Y - 3.4)
    )
    return blue_ensign(badge)


def _fm():
    out = field("#75B2DD")
    for dx, dy in ((0, -5.4), (-6.0, 0), (6.0, 0), (0, 5.4)):
        out += star(WH, W / 2 + dx, H / 2 + dy, 2.2)
    return out


def _gd():
    red, yel, green = "#CE1126", "#FCD116", "#007A5E"
    b = H / 7
    out = field(red)
    x0, y0, x1, y1 = b, b, W - b, H - b
    out += poly(yel, (x0, y0), (x1, y0), (W / 2, H / 2)) + poly(yel, (x0, y1), (x1, y1), (W / 2, H / 2))
    out += poly(green, (x0, y0), (W / 2, H / 2), (x0, y1)) + poly(green, (x1, y0), (W / 2, H / 2), (x1, y1))
    out += disc(red, W / 2, H / 2, 2.9) + star(yel, W / 2, H / 2, 2.4)
    for x in (W / 4, W / 2, 3 * W / 4):
        out += star(yel, x, b / 2, 1.3) + star(yel, x, H - b / 2, 1.3)
    return out + e.leaf("#E38C0B", W * 0.17, H / 2, 3.6)


def _ge():
    red = "#FF0000"
    out = field(WH) + box(red, W / 2 - 2.2, 0, 4.4, H) + box(red, 0, H / 2 - 2.2, W, 4.4)
    for cx in (W / 4 - 0.6, 3 * W / 4 + 0.6):
        for cy in (H / 4 - 0.6, 3 * H / 4 + 0.6):
            out += box(red, cx - 0.6, cy - 2.2, 1.2, 4.4) + box(red, cx - 2.2, cy - 0.6, 4.4, 1.2)
    return out


def _gg():
    red, gold = "#E8112D", "#F9DD16"
    out = field(WH) + box(red, W / 2 - 2.4, 0, 4.8, H) + box(red, 0, H / 2 - 2.4, W, 4.8)
    return out + box(gold, W / 2 - 0.8, H / 2 - 7, 1.6, 14) + box(gold, W / 2 - 7, H / 2 - 0.8, 14, 1.6)


def _gi():
    red, gold = "#DA000C", "#F8D80F"
    out = hs(WH, red, w=(2, 1))
    cx, base = W / 2, H * 0.67
    out += box(red, cx - 5, base - 5, 10, 5.2) + box(red, cx - 6, base - 8.4, 3, 4) + box(red, cx + 3, base - 8.4, 3, 4)
    out += box(red, cx - 1.8, base - 9.8, 3.6, 5) + box(BK, cx - 1, base - 2.6, 2, 2.6)
    return out + box(gold, cx - 0.5, base + 1, 1, 5.4) + ring(gold, cx, base + 6.8, 1.1, 0.7)


def _gl():
    red = "#C8102E"
    cx, cy, r = W * 7 / 18, H / 2, H / 3
    out = hs(WH, red)
    out.append(f'<path fill="{red}" d="M{cx - r} {cy}A{r} {r} 0 0 1 {cx + r} {cy}Z"/>')
    out.append(f'<path fill="{WH}" d="M{cx - r} {cy}A{r} {r} 0 0 0 {cx + r} {cy}Z"/>')
    return out


def _gq():
    out = hs("#3E9A00", WH, "#E32118") + hoist_triangle("#0073CE", W * 0.2)
    out += e.shield("#C0C0C0", W / 2, H / 2, 4.4) + e.tree("#3E9A00", W / 2, H / 2, 3.2)
    return out + [s for i in range(6) for s in star("#F2C200", W / 2 - 3.1 + i * 1.24, H / 2 - 3.4, 0.5)]


def _gr():
    blue = "#0D5EAF"
    out = hs(*([blue, WH] * 4 + [blue]))
    cw, ch = W * 0.37, H * 5 / 9
    t = H / 9
    return out + box(blue, 0, 0, cw, ch) + box(WH, cw / 2 - t / 2, 0, t, ch) + box(WH, 0, ch / 2 - t / 2, cw, t)


def _gs():
    badge = e.shield("#6ABCEB", FLY_X, FLY_Y + 0.6, 9.4) + poly(
        "#D52B1E", (FLY_X - 3.76, FLY_Y - 3.6), (FLY_X + 3.76, FLY_Y - 3.6), (FLY_X, FLY_Y - 1)
    )
    badge += e.beast("#F2C200", FLY_X, FLY_Y + 1.6, 4.6)
    return blue_ensign(badge)


def _gt():
    sky = "#4997D0"
    out = vs(sky, WH, sky) + e.wreath("#4A8D2E", W / 2, H / 2, 4.6, 1.0)
    return out + poly(
        "#3A8E3A",
        (W / 2 - 2.2, H / 2 + 1.6),
        (W / 2 + 0.4, H / 2 - 2.8),
        (W / 2 + 2.6, H / 2 - 0.8),
        (W / 2 + 0.4, H / 2 + 2),
    )


def _gu():
    navy, red = "#00297B", "#C62139"
    out = field(red) + box(navy, 1.2, 1.2, W - 2.4, H - 2.4)
    out += [f'<ellipse fill="#6BB6E8" stroke="{red}" stroke-width="0.6" cx="{W / 2}" cy="{H / 2}" rx="3.6" ry="6.2"/>']
    return out + box("#F2C200", W / 2 - 3.4, H / 2 + 2.4, 6.8, 1.4) + e.palm("#0A7A3A", W / 2, H / 2, 5.6)


def _gw():
    out = hs("#FCD116", "#009E49") + box("#CE1126", 0, 0, W / 3, H)
    return out + star(BK, W / 6, H / 2, 3.4)


def _gy():
    green, red, yel = "#009E49", "#CE1126", "#FCD116"
    out = field(green) + poly(WH, (0, 0), (W, H / 2), (0, H)) + poly(yel, (0, 1.1), (W - 2.2, H / 2), (0, H - 1.1))
    return out + poly(BK, (0, 0), (W / 2, H / 2), (0, H)) + poly(red, (0, 1.2), (W / 2 - 2.2, H / 2), (0, H - 1.2))


def _hk():
    red = "#DE2910"
    petal = [
        f'<path fill="{WH}" d="M{W / 2} {H / 2}C{W / 2 - 3.6} {H / 2 - 2} {W / 2 - 2.6} {H / 2 - 7.6} {W / 2 + 0.6} {H / 2 - 8.2}'
        f'C{W / 2 - 0.8} {H / 2 - 5.8} {W / 2 + 1.6} {H / 2 - 3} {W / 2} {H / 2}Z"/>'
    ]
    petal += star(red, W / 2 - 0.4, H / 2 - 5, 0.7)
    out = field(red)
    for i in range(5):
        out += turn(petal, i * 72 + 8, W / 2, H / 2)
    return out


def _hn():
    blue = "#0073CF"
    out = hs(blue, WH, blue)
    for dx, dy in ((0, 0), (-3.6, -1.6), (-3.6, 1.6), (3.6, -1.6), (3.6, 1.6)):
        out += star(blue, W / 2 + dx, H / 2 + dy, 1.0)
    return out


def _hr():
    red, blue = "#FF0000", "#171796"
    out = hs(red, WH, blue)
    s, cx, cy = 1.1, W / 2, H / 2 + 0.8
    out += e.shield(WH, cx, cy + 0.8, 7.6, 5.5)
    for i in range(5):
        for j in range(5):
            if (i + j) % 2 == 0:
                out += box(red, cx - 2.75 + i * s, cy - 2.95 + j * s, s, s)
    return out + [b for i in range(5) for b in box("#0093DD" if i % 2 else blue, cx - 2.75 + i * s, cy - 4.4, s, 1.3)]


def _ht():
    out = hs("#00209F", "#D21034") + box(WH, W / 2 - 4.4, H / 2 - 3.4, 8.8, 6.8)
    return out + e.palm("#016A16", W / 2, H / 2 - 0.4, 5) + box("#016A16", W / 2 - 3.4, H / 2 + 2.2, 6.8, 0.8)


def _il():
    blue = "#0038B8"
    out = field(WH) + box(blue, 0, H * 0.094, W, H * 0.144) + box(blue, 0, H * 0.762, W, H * 0.144)
    for rot in (0, 180):
        pts = [
            (W / 2 + 4.6 * math.cos(math.radians(a + rot)), H / 2 + 4.6 * math.sin(math.radians(a + rot)))
            for a in (-90, 30, 150)
        ]
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        out.append(f'<polygon fill="none" stroke="{blue}" stroke-width="0.9" points="{coords}"/>')
    return out


def _im():
    red = "#CF142B"
    leg = [
        f'<path fill="none" stroke="{WH}" stroke-width="1.7" stroke-linejoin="round" d="M{W / 2} {H / 2}L{W / 2} {H / 2 - 5.6}L{W / 2 + 3.2} {H / 2 - 7.2}"/>'
    ]
    leg += [
        f'<path fill="none" stroke="#F2C200" stroke-width="1.7" d="M{W / 2 + 2.6} {H / 2 - 6.9}L{W / 2 + 3.6} {H / 2 - 7.4}"/>'
    ]
    out = field(red)
    for i in range(3):
        out += turn(leg, i * 120 + 10, W / 2, H / 2)
    return out


def _in():
    out = hs("#FF9933", WH, "#138808")
    return out + e.wheel("#000080", W / 2, H / 2, 3.4, 24)


def _io():
    blue = "#000080"
    out = field(WH)
    for i in range(7):
        y = 12.5 + i * 1.65
        out.append(
            f'<path fill="none" stroke="{blue}" stroke-width="0.75" d="M0 {y}q2 -0.9 4 0t4 0t4 0t4 0t4 0t4 0t4 0t4 0"/>'
        )
    for i in range(3):
        out.append(
            f'<path fill="none" stroke="{blue}" stroke-width="0.75" d="M16 {1.6 + i * 3.4}q2 -0.9 4 0t4 0t4 0t4 0"/>'
        )
    out += canton(union())
    return out + e.palm("#118B2C", W * 0.75, H * 0.52, 12) + e.crown("#F2C200", W * 0.75, H * 0.2, 3)


def _iq():
    return hs("#CE1126", WH, BK) + e.script("#007A3D", W / 2, H / 2 + 1.4, 13, 0.9)


def _ir():
    green, red = "#239F40", "#DA0000"
    out = hs(green, WH, red)
    cx, cy = W / 2, H / 2
    out += crescent(red, cx - 0.9, cy, 2.8, -1.1, 2.6) + crescent(red, cx + 0.9, cy, 2.8, 1.1, 2.6)
    return out + box(red, cx - 0.35, cy - 3, 0.7, 6) + poly(red, (cx - 0.9, cy - 3), (cx + 0.9, cy - 3), (cx, cy - 4.2))


FLAGS = {
    "de": lambda: hs(BK, "#DD0000", "#FFCE00"),
    "dj": _dj,
    "dk": lambda: nordic("#C8102E", 14 / 37, (WH, H * 4 / 28)),
    "dm": _dm,
    "do": _do,
    "dz": _dz,
    "ec": _ec,
    "ee": lambda: hs("#0072CE", BK, WH),
    "eg": _eg,
    "eh": _eh,
    "er": _er,
    "es": _es,
    "et": _et,
    "fi": lambda: nordic(WH, 6.5 / 18, ("#002F6C", H * 3 / 11)),
    "fj": _fj,
    "fk": _fk,
    "fm": _fm,
    "fo": lambda: nordic(WH, 8 / 22, ("#0065BD", H * 4 / 16), ("#EF303E", H * 2 / 16)),
    "fr": lambda: vs("#0055A4", WH, "#EF4135"),
    "ga": lambda: hs("#009E60", "#FCD116", "#3A75C4"),
    "gb": union,
    "gd": _gd,
    "ge": _ge,
    "gg": _gg,
    "gh": lambda: hs("#CE1126", "#FCD116", "#006B3F") + star(BK, W / 2, H / 2, 4.0),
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
    "in": _in,
    "io": _io,
    "iq": _iq,
    "ir": _ir,
    "is": lambda: nordic("#02529C", 9 / 25, (WH, H * 4 / 18), ("#DC1E35", H * 2 / 18)),
    "it": lambda: vs("#009246", WH, "#CE2B37"),
}

_SUN = sun
