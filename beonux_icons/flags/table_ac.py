"""Flags A to C, each from its construction sheet, composed in the circle (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import blue_ensign, red_ensign
from .draw import (
    H,
    W,
    band,
    box,
    crescent,
    disc,
    ellipse,
    field,
    hoist_triangle,
    hs,
    path,
    poly,
    recentre,
    star,
    stars_ring,
    sun,
    turn,
    vs,
)
from .golden import SECTION, C, place, position, size

WH, BK = "#FFFFFF", "#000000"
U = 20  # an emblem's box: drawn centred on (0, 0), 20 units across (golden.place)


def _ad():
    yel, red = "#FEDD00", "#D50032"
    arms = e.shield(red, 0, 0, U) + e.quartered(0, 0.4, U - 3.2, yel, red)
    return vs("#10069F", yel, red, w=(8, 9, 8)) + place(arms, 0, 0, 2)


def _af():
    seal = e.wreath(WH, 0, 0, 8.4, 1.8) + box(WH, -3.4, -1, 6.8, 5) + path(WH, "M-3.4 -1A3.4 3.4 0 0 1 3.4 -1Z")
    seal += box("#D32011", -1, 0.6, 2, 3.4)
    return vs(BK, "#D32011", "#007A36") + place(seal, 0, 0, 2)


def _ag():
    red, blu, yel = "#CE1126", "#0072C6", "#FCD116"
    y1, y2 = position(-1), position(1) - 1.2
    x1, x2 = W / 2 * y1 / H, W / 2 * y2 / H
    out = field(red) + poly(WH, (0, 0), (W, 0), (W / 2, H))
    out += poly(BK, (0, 0), (W, 0), (W - x1, y1), (x1, y1))
    out += place(sun(yel, 0, 0, 5, 16, 10), 0, -1, 2)
    return out + poly(blu, (x1, y1), (W - x1, y1), (W - x2, y2), (x2, y2))


def _ai():
    badge = e.shield(WH, 0, 0, U)
    badge += box("#00A2DD", -8, 3.2, 16, 3.6)
    badge += [p for dx in (-4.4, 0, 4.4) for p in disc("#F36E1E", dx, -3.4, 2.2)]
    return blue_ensign(place(badge, 2, 0, 2))


def _ao():
    red, yel = "#CC092F", "#FFCB00"
    emblem = [f'<path fill="none" stroke="{yel}" stroke-width="2.4" d="M6.2 -5.6A8 8 0 1 1 -6.4 5.2"/>']
    emblem += band(yel, -7.4, 6.6, 5.4, -3.2, 2.2) + star(yel, -2.6, -3.6, 3.6)
    return hs(red, BK) + place(emblem, 0, 0, 1)


def _aq():
    land = [
        (-9.8, -8.8),
        (-8.2, -7.2),
        (-6.4, -5.2),
        (-4.4, -4.6),
        (-2.2, -6.4),
        (1.4, -7.6),
        (5.0, -7.2),
        (7.8, -5.2),
        (9.4, -2.0),
        (9.6, 1.6),
        (8.2, 5.0),
        (5.4, 7.6),
        (1.8, 8.6),
        (-1.0, 7.8),
        (-2.0, 5.0),
        (-4.0, 3.2),
        (-6.6, 2.8),
        (-8.0, 0.8),
        (-7.4, -1.8),
        (-8.4, -4.8),
    ]
    pts = " ".join(f"{x:g},{y:g}" for x, y in land)
    shape = [f'<polygon fill="{WH}" stroke="{WH}" stroke-width="0.8" stroke-linejoin="round" points="{pts}"/>']
    return field("#3A7DCE") + place(shape, 0, 0, 1)


def _ar():
    sky, gold = "#74ACDF", "#F6B40E"
    return hs(sky, WH, sky) + place(sun(gold, 0, 0, 5.2, 16, 10) + disc("#85340A", 0, 0, 1.2), 0, 0, 3)


def _as():
    blue, red, brown = "#002B7F", "#BF0A30", "#A6573B"
    out = field(blue) + poly(red, (W, 0), (0, C), (W, H)) + poly(WH, (W, 2.2), (4.2, C), (W, H - 2.2))
    return out + place(e.eagle(brown, 0, 0, U), 2, 0, 2)


def _au():
    return blue_ensign(
        place(star(WH, 0, 0, 10, 7, inner=e.SEVEN_INNER), -2, 2, 3),
        place(e.southern_cross(WH, 0, 0, 24), 2, 0, 1),
    )


def _aw():
    blue, yel, red = "#418FDE", "#FBE122", "#EF3340"
    out = field(blue) + box(yel, 0, position(1), W, 1.6) + box(yel, 0, position(1) + 3.2, W, 1.6)
    return out + place(star(WH, 0, 0, 10, 4, inner=0.28) + star(red, 0, 0, 8, 4, inner=0.24), -2, -2, 2)


def _ax():
    blue, yel, red = "#0064AD", "#FFD300", "#DA0E15"
    return _nordic(blue, (yel, H * 5 / 17), (red, H * 3 / 17))


def _nordic(ground: str, *crosses: tuple[str, float]) -> list[str]:
    """A Nordic cross: its upright on the golden section of the diameter, bands outer to inner."""
    out = field(ground)
    for c, t in crosses:
        out += box(c, SECTION - t / 2, 0, t, H) + box(c, 0, C - t / 2, W, t)
    return out


def _az():
    blue, red, green = "#00B5E2", "#EF3340", "#509E2F"
    emblem = crescent(WH, -2.4, 0, 8.4, 2.2, 7.0) + star(WH, 6.4, 0, 3.4, 8, inner=0.5)
    return hs(blue, red, green) + place(emblem, 0, 0, 2)


def _ba():
    blue, yel = "#002395", "#FECB00"
    x0, x1 = position(-3), position(3)
    out = field(blue) + poly(yel, (x0, 0), (x1, 0), (x1, H))
    for i in range(-1, 9):
        t = i / 8
        out += star(WH, x0 - 2.4 + t * (x1 - x0), t * H, 1.4)
    return out


def _bb():
    ultra, gold = "#00267F", "#FFC726"
    trident = [
        (-0.9, 9.6),
        (-0.9, 1.8),
        (-5.0, 1.2),
        (-6.0, -7.4),
        (-4.2, -5.6),
        (-3.6, -0.9),
        (-0.9, -0.9),
        (-0.9, -6.8),
        (0, -9.8),
        (0.9, -6.8),
        (0.9, -0.9),
        (3.6, -0.9),
        (4.2, -5.6),
        (6.0, -7.4),
        (5.0, 1.2),
        (0.9, 1.8),
        (0.9, 9.6),
    ]
    return vs(ultra, gold, ultra) + place(poly(BK, *trident), 0, 0, 1)


def _bd():
    return field("#006A4E") + place(disc("#F42A41", 0, 0, 10), -1, 0, 1)


def _bh():
    red = "#CE1126"
    base, tip = position(-3), position(-1)
    teeth = [(0, -1), (base, -1)]
    for i in range(5):
        y0 = H * i / 5
        teeth += [(tip, y0 + H / 10), (base, y0 + H / 5)]
    return field(red) + poly(WH, *teeth, (base, H + 1), (0, H + 1))


def _bi():
    red, green = "#CE1126", "#1EB53A"
    out = field(green) + poly(red, (0, 0), (W, 0), (C, C)) + poly(red, (0, H), (W, H), (C, C))
    out += band(WH, 0, 0, W, H, 3.0) + band(WH, 0, H, W, 0, 3.0)
    emblem = disc(WH, 0, 0, 10)
    for dx, dy in ((0, -3.6), (-3.2, 2.0), (3.2, 2.0)):
        emblem += star(red, dx, dy, 2.8, 6, inner=0.55) + star(green, dx, dy, 2.0, 6, inner=0.55)
        emblem += star(red, dx, dy, 1.5, 6, inner=0.55)
    return out + place(emblem, 0, 0, 1)


def _bj():
    return hs("#FCD116", "#E8112D") + box("#008751", 0, 0, position(-1), H)


def _bm():
    badge = e.shield(WH, 0, 0, U) + e.beast("#C8102E", 0, -2.2, 13)
    return red_ensign(place(badge, 2, 0, 2))


def _bn():
    yel, red = "#F7E017", "#CF1126"
    out = field(yel) + band(WH, 0, H * 0.22, W, H * 0.62, 3.6) + band(BK, 0, H * 0.38, W, H * 0.78, 2.6)
    crest = crescent(red, 0, 2.4, 7.6, 0, 6.4, dy=-2.6) + box(red, -0.9, -8.4, 1.8, 10.4)
    crest += poly(red, (-5.4, -6.6), (5.4, -6.6), (0, -9.8)) + box(red, -5.4, 8.6, 10.8, 1.4)
    return out + place(crest, 0, 0, 1)


def _br():
    green, yel, blue = "#009C3B", "#FFDF00", "#002776"
    hx, hy = size(1) + size(3), size(1) + size(4)
    out = field(green) + poly(yel, (C - hx, C), (C, C - hy), (C + hx, C), (C, C + hy))
    globe = disc(blue, 0, 0, 10)
    globe.append(f'<path fill="none" stroke="{WH}" stroke-width="1.8" d="M-10 -1.4Q0 -6.4 10 3"/>')
    for dx, dy in ((-4.2, 3.4), (1.2, 5.4), (4.6, 2.4), (2.0, 1.2), (-0.8, 7.4), (5.8, 6.0), (-6.4, 5.8)):
        globe += disc(WH, dx, dy, 0.8)
    return out + place(globe, 0, 0, 2)


def _bt():
    yel, orange = "#FFD520", "#FF4E12"
    out = poly(yel, (0, 0), (W, 0), (0, H)) + poly(orange, (W, 0), (W, H), (0, H))
    return out + place(e.druk(WH, 0, 0, U), 0, 0, 1)


def _by():
    red, green = "#C8313E", "#4AA657"
    edge = position(-3)
    out = hs(red, green, w=(2, 1)) + box(WH, 0, 0, edge, H)
    for i in range(7):
        y = H * (i + 0.5) / 7
        out += poly(red, (edge / 2 + 0.6, y - 1.4), (edge - 0.5, y), (edge / 2 + 0.6, y + 1.4), (1.7, y))
    return out


def _bz():
    blue, red, green = "#171696", "#D90F19", "#2F8A3B"
    seal = disc(WH, 0, 0, 10) + e.wreath(green, 0, 0, 8.2, 1.6) + e.shield(blue, 0, -0.4, 10)
    return hs(red, blue, red, w=(1, 8, 1)) + place(seal, 0, 0, 1)


def _cc():
    green, yel = "#008000", "#FFE000"
    out = field(green) + place(e.southern_cross(yel, 0, 0, 24, k=7, small=True), 2, 0, 1)
    out += place(disc(yel, 0, 0, 10) + e.palm(green, 0, 0.6, 15), -2, -2, 2)
    return out + place(crescent(yel, 0, 0, 10, 3.6, 8.4), -1, 2, 3)


def _cd():
    sky, yel, red = "#007FFF", "#F7D618", "#CE1021"
    out = field(sky) + band(yel, 0, H, W, 0, 7.2) + band(red, 0, H, W, 0, 5.0)
    return out + place(star(yel, 0, 0, 10), -2, -2, 2)


def _cf():
    blue, green, yel, red = "#003082", "#289728", "#FFCE00", "#D21034"
    out = hs(blue, WH, green, yel) + box(red, C - 2.75, 0, 5.5, H)
    return out + place(star(yel, 0, 0, 10), -2, -3, 4)


def _cg():
    green, yel, red = "#009543", "#FBDE4A", "#DC241F"
    return (
        poly(green, (0, 0), (W * 0.62, 0), (0, H))
        + poly(red, (W, 0), (W, H), (W * 0.38, H))
        + poly(yel, (W * 0.62, 0), (W, 0), (W * 0.38, H), (0, H))
    )


def _ch():
    arms = box(WH, -3, -10, 6, 20) + box(WH, -10, -3, 20, 6)
    return field("#DA291C") + place(arms, 0, 0, 1)


def _ck():
    return blue_ensign(place(stars_ring(WH, 0, 0, 7.6, 15, 1.9), 2, 1, 2))


def _cl():
    blue, red = "#0039A6", "#D52B1E"
    return hs(WH, red) + box(blue, 0, 0, C, C) + place(star(WH, 0, 0, 10), -2, -2, 3)


def _cn():
    red, yel = "#EE1C25", "#FFFF00"
    out = field(red) + place(star(yel, 0, 0, 10), -2, -2, 2)
    bx, by, u = position(-2), position(-2), 1.15
    for x, y in ((5, -3), (7, -1), (7, 2), (5, 4)):
        rot = math.degrees(math.atan2(-y, -x)) + 90
        out += star(yel, bx + x * u, by + y * u, size(4), rot=rot)
    return out


def _cu():
    blue, red = "#002A8F", "#CF142B"
    out = hs(blue, WH, blue, WH, blue) + hoist_triangle(red, C)
    return out + place(star(WH, 0, 0, 10), -2, 0, 3)


def _cv():
    blue, red, yel = "#003893", "#CF2027", "#F7D116"
    out = hs(blue, WH, red, WH, blue, w=(6, 1, 1, 1, 3))
    return out + place(stars_ring(yel, 0, 0, 8, 10, 1.7), -1, 1, 1)


def _cw():
    blue, yel = "#002B7F", "#F9E814"
    out = hs(blue, yel, blue, w=(5, 1, 2))
    return out + place(star(WH, 0, 0, 10), -3, -1, 4) + place(star(WH, 0, 0, 10), -1, -2, 3)


def _cx():
    blue, green, yel = "#0021AD", "#1C8A42", "#FFC639"
    out = poly(green, (0, 0), (W, 0), (W, H)) + poly(blue, (0, 0), (W, H), (0, H))
    out += place(e.southern_cross(WH, 0, 0, 24), -2, 2, 2)
    out += place(disc(yel, 0, 0, 10) + disc(green, 1.6, 1.0, 4.4), 0, 0, 3)
    bird = poly(yel, (1.6, -0.6), (6.4, -2.6), (9.8, -2.2), (6.8, 0.2), (2.4, 1.0))
    bird += poly(yel, (3.4, -1.2), (-0.6, -8.0), (6.4, -2.0)) + poly(yel, (4.0, 0.2), (2.0, 5.6), (6.0, -0.4))
    bird.append(
        f'<path fill="none" stroke="{yel}" stroke-width="1.2" stroke-linecap="round" d="M2.4 0.2Q-3 0.6 -9.6 5.4"/>'
    )
    return out + place(bird, 2, -2, 2)


def _branch(c: str, sign: int) -> list[str]:
    """One olive branch of Cyprus: a curved stem with five leaves, mirrored by `sign`."""
    out = [
        f'<path fill="none" stroke="{c}" stroke-width="1.2" stroke-linecap="round" '
        f'd="M{sign * 0.8} 6Q{sign * 8} 6 {sign * 9.6} -1"/>'
    ]
    for t in (0.2, 0.4, 0.6, 0.8, 1.0):
        x = (1 - t) ** 2 * 0.8 + 2 * (1 - t) * t * 8 + t * t * 9.6
        y = (1 - t) ** 2 * 6 + 2 * (1 - t) * t * 6 + t * t * -1
        out += turn(ellipse(c, sign * x, y - 1.2, 0.9, 1.9), sign * (20 + 40 * t), sign * x, y - 1.2)
    return out


def _cy():
    copper, olive = "#D57800", "#4E5B31"
    d = "M9 10.6L13.2 9.4L17 9.8L22.4 7L24 7.4L20.4 10L19.8 12.2L16.4 13.4L12.6 12.4L10.4 12.6Z"
    out = field(WH) + place(recentre(path(copper, d), 16.5, 10.2, 7.6), 0, -1, 1)
    return out + place(_branch(olive, -1) + _branch(olive, 1), 0, 2, 2)


FLAGS = {
    "ad": _ad,
    "ae": lambda: hs("#00732F", WH, BK) + box("#FF0000", 0, 0, position(-2), H),
    "af": _af,
    "ag": _ag,
    "ai": _ai,
    "al": lambda: field("#E41E20") + place(e.eagle(BK, 0, 0, U, heads=2), 0, 0, 1),
    "am": lambda: hs("#D90012", "#0033A0", "#F2A800"),
    "ao": _ao,
    "aq": _aq,
    "ar": _ar,
    "as": _as,
    "at": lambda: hs("#ED2939", WH, "#ED2939"),
    "au": _au,
    "aw": _aw,
    "ax": _ax,
    "az": _az,
    "ba": _ba,
    "bb": _bb,
    "bd": _bd,
    "be": lambda: vs(BK, "#FAE042", "#ED2939"),
    "bf": lambda: hs("#EF2B2D", "#009E49") + place(star("#FCD116", 0, 0, 10), 0, 0, 2),
    "bg": lambda: hs(WH, "#00966E", "#D62612"),
    "bh": _bh,
    "bi": _bi,
    "bj": _bj,
    "bm": _bm,
    "bn": _bn,
    "bo": lambda: hs("#D52B1E", "#F9E300", "#007934"),
    "br": _br,
    "bs": lambda: hs("#00778B", "#FFC72C", "#00778B") + hoist_triangle(BK, C),
    "bt": _bt,
    "bw": lambda: hs("#75AADB", WH, BK, WH, "#75AADB", w=(9, 1, 4, 1, 9)),
    "by": _by,
    "bz": _bz,
    "ca": lambda: vs("#D80621", WH, "#D80621", w=(1, 2, 1)) + place(e.leaf("#D80621", 0, 0, U), 0, 0, 1),
    "cc": _cc,
    "cd": _cd,
    "cf": _cf,
    "cg": _cg,
    "ch": _ch,
    "ci": lambda: vs("#F77F00", WH, "#009E60"),
    "ck": _ck,
    "cl": _cl,
    "cm": lambda: vs("#007A5E", "#CE1126", "#FCD116") + place(star("#FCD116", 0, 0, 10), 0, 0, 3),
    "cn": _cn,
    "co": lambda: hs("#FCD116", "#003893", "#CE1126", w=(2, 1, 1)),
    "cr": lambda: hs("#002B7F", WH, "#CE1126", WH, "#002B7F", w=(1, 1, 2, 1, 1)),
    "cu": _cu,
    "cv": _cv,
    "cw": _cw,
    "cx": _cx,
    "cy": _cy,
    "cz": lambda: hs(WH, "#D7141A") + hoist_triangle("#11457E", C),
}
