"""Flags J to M, each from its construction sheet, composed in the circle (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import blue_ensign
from .draw import H, W, band, box, crescent, disc, field, hoist_triangle, hs, path, poly, ring, star, sun, vs
from .golden import C, place, position

WH, BK = "#FFFFFF", "#000000"
U = 20  # an emblem's box: drawn centred on (0, 0), 20 units across (golden.place)


def _je():
    red, gold = "#CF142B", "#F2C200"
    out = field(WH) + band(red, 0, 0, W, H, 2.8) + band(red, 0, H, W, 0, 2.8)
    badge = e.shield(gold, 0, 2, 16) + e.shield(red, 0, 2, 13.6, 10.4) + e.crown(gold, 0, -7.4, 6)
    badge += [p for y in (-2.4, 1.2, 4.8) for p in box(gold, -3.2 + abs(y) * 0.2, y - 0.6, 6.4 - abs(y) * 0.4, 1.2)]
    return out + place(badge, 0, -2, 2)


def _jm():
    gold, green = "#FED100", "#009B3A"
    out = field(BK) + poly(green, (0, 0), (W, 0), (C, C)) + poly(green, (0, H), (W, H), (C, C))
    return out + band(gold, 0, 0, W, H, 3.0) + band(gold, 0, H, W, 0, 3.0)


def _jo():
    out = hs(BK, WH, "#007A3D") + hoist_triangle("#CE1126", C)
    return out + place(star(WH, 0, 0, 10, 7, inner=0.5), -2, 0, 3)


def _ke():
    red, green = "#BB0000", "#006600"
    out = hs(BK, WH, red, WH, green, w=(6, 1, 4, 1, 6))
    emblem: list[str] = []
    for sign in (-1, 1):
        emblem += band(WH, -sign * 6.2, -9.4, sign * 6.2, 9.4, 0.9)
        emblem += poly(WH, (-sign * 6.6, -10), (-sign * 5.0, -9.2), (-sign * 6.0, -7.6))
    emblem.append(f'<ellipse fill="{red}" stroke="{BK}" stroke-width="1.2" cx="0" cy="0" rx="4.4" ry="9.2"/>')
    emblem += box(BK, -3.4, -6.6, 6.8, 2.0) + box(BK, -3.4, 4.6, 6.8, 2.0) + disc(WH, 0, 0, 1.1)
    return out + place(emblem, 0, 0, 1)


def _kg():
    red, yel = "#E8112D", "#FFEF00"
    emblem = sun(yel, 0, 0, 5.6, 40, 10) + ring(red, 0, 0, 4.0, 1.3)
    for dy in (-1.4, 1.4):
        emblem.append(
            f'<path fill="none" stroke="{red}" stroke-width="0.8" d="M-3.4 {dy * 1.2}Q0 {-dy * 1.6} 3.4 {dy * 1.2}"/>'
        )
    return field(red) + place(emblem, 0, 0, 1)


def _kh():
    blue, red = "#032EA1", "#E00025"
    temple = box(WH, -10, 5.2, 20, 1.8) + box(WH, -8.4, 1.8, 16.8, 3.4)
    for x, h in ((-7.0, 5.0), (-3.6, 6.8), (0, 8.8), (3.6, 6.8), (7.0, 5.0)):
        temple += poly(WH, (x - 1.4, 1.8), (x + 1.4, 1.8), (x, 1.8 - h))
    return hs(blue, red, blue, w=(1, 2, 1)) + place(temple, 0, 0, 1)


def _ki():
    red, blue, gold = "#CE1126", "#003F87", "#FCD116"
    out = field(red) + place(sun(gold, 0, 0, 5.2, 17, 10), 0, 0, 2) + box(blue, 0, C, W, C)
    for y in (C + 2.0, C + 5.4, C + 8.8):
        out.append(
            f'<path fill="none" stroke="{WH}" stroke-width="1.6" d="M-1 {y}q1.5 -1.2 3 0t3 0t3 0t3 0t3 0t3 0t3 0t3 0"/>'
        )
    bird = poly(gold, (-10, 1.6), (-2.6, -1.6), (0, -0.4), (2.6, -2.2), (10, -4.6), (3.6, 1.6), (0, 2.0))
    return out + place(bird, 0, -2, 2)


def _km():
    out = hs("#FFC61E", WH, "#CE1126", "#3A75C4") + hoist_triangle("#3D8E33", C)
    emblem = crescent(WH, 1.2, 0, 9.0, 3.0, 7.6)
    for i in range(4):
        emblem += star(WH, 6.0, -5.4 + i * 3.6, 1.5)
    return out + place(emblem, -3, 0, 2)


def _kn():
    green, red, yel = "#009E49", "#CE1126", "#FCD116"
    out = poly(green, (0, 0), (W, 0), (0, H)) + poly(red, (W, 0), (W, H), (0, H))
    out += band(yel, 0, H, W, 0, 7.6) + band(BK, 0, H, W, 0, 5.0)
    return out + place(star(WH, 0, 0, 10, rot=45), -1, 1, 3) + place(star(WH, 0, 0, 10, rot=45), 1, -1, 3)


def _kp():
    blue, red = "#024FA2", "#ED1C27"
    out = hs(blue, WH, red, WH, blue, w=(6, 1, 16, 1, 6))
    return out + place(disc(WH, 0, 0, 10) + star(red, 0, 0, 9.6), -2, 0, 2)


def _trigram(kind: str, deg: float) -> list[str]:
    """A trigram on the diagonal at `deg`: bars from 5.4 to 9.8 out; kind has 1 (solid) or 0 (broken) per bar."""
    out: list[str] = []
    for i, solid in enumerate(kind):
        y = -9.8 + i * 1.65
        if solid == "1":
            out += box(BK, -2.5, y, 5.0, 1.1)
        else:
            out += box(BK, -2.5, y, 2.2, 1.1) + box(BK, 0.3, y, 2.2, 1.1)
    return [f'<g transform="translate({C:g} {C:g}) rotate({deg:g})">{"".join(out)}</g>']


def _kr():
    red, blue = "#CD2E3A", "#0047A0"
    red_half = "M-10 0A10 10 0 0 1 10 0A5 5 0 0 0 0 0A5 5 0 0 1 -10 0Z"
    out = field(WH) + place(disc(blue, 0, 0, 10) + path(red, red_half), 0, 0, 2, turn=45)
    for kind, deg in (("111", -45), ("010", 45), ("101", -135), ("000", 135)):
        out += _trigram(kind, deg)
    return out


def _ky():
    badge = e.shield(WH, 0, 0, U) + box("#CE1126", -8, -10, 16, 4.6)
    badge += box("#3A75C4", -8, 1.8, 16, 1.8) + box("#3A75C4", -6.8, 5.0, 13.6, 1.8)
    badge += [p for dx in (-4.2, 0, 4.2) for p in star("#009E49", dx, -2.0, 1.9)]
    return blue_ensign(place(badge, 2, 0, 2))


def _kz():
    sky, gold = "#00AFCA", "#FEC50C"
    out = field(sky)
    for i in range(5):
        y = 4.6 + i * 3.2
        out += poly(
            gold, (position(-3), y - 1.4), (position(-3) + 1.1, y), (position(-3), y + 1.4), (position(-3) - 1.1, y)
        )
    emblem = sun(gold, 0, -3.4, 4.2, 32, 6.6)
    emblem += poly(
        gold,
        (-10, 4.4),
        (-7, 4.6),
        (-3.6, 4.4),
        (0, 5.4),
        (3.6, 4.4),
        (7, 4.6),
        (10, 4.4),
        (4, 6.8),
        (1.2, 7.8),
        (0, 9.8),
        (-1.2, 7.8),
        (-4, 6.8),
    )
    return out + place(emblem, 1, 0, 1)


def _lc():
    sky, gold = "#65CFFF", "#FCD116"
    emblem = poly(WH, (0, -10), (6.8, 10), (-6.8, 10)) + poly(BK, (0, -6.6), (5.4, 10), (-5.4, 10))
    emblem += poly(gold, (0, 0.4), (6.8, 10), (-6.8, 10))
    return field(sky) + place(emblem, 0, 0, 1)


def _lk():
    gold, maroon = "#FFBE29", "#8D153A"
    inner = (
        box("#00534E", 1.2, 0, 3.4, H)
        + box("#E57200", 4.6, 0, 3.4, H)
        + box(maroon, 9.2, 0, W - 9.2, H)
        + place(e.beast(gold, 0, 0, U), 2, 0, 2)
    )
    for x, y in ((10.6, 4.4), (10.6, 17.6), (18.2, 6.0), (18.2, 16.0)):
        inner += disc(gold, x, y, 0.8)
    return [
        *field(gold),
        f'<clipPath id="lk-panel"><circle cx="{C:g}" cy="{C:g}" r="9.6"/></clipPath>',
        f'<g clip-path="url(#lk-panel)">{"".join(inner)}</g>',
    ]


def _lr():
    red, blue = "#BF0A30", "#002868"
    out = hs(*([red, WH] * 5 + [red]))
    return out + box(blue, 0, 0, C, H * 5 / 11) + place(star(WH, 0, 0, 10), -2, -2, 3)


def _ls():
    blue, green = "#00209F", "#009543"
    hat = poly(BK, (0, -5.4), (8.0, 3.8), (-8.0, 3.8)) + box(BK, -9.6, 3.2, 19.2, 2.2) + disc(BK, 0, -5.4, 1.4)
    return hs(blue, WH, green, w=(3, 4, 3)) + place(hat, 0, 0, 1)


def _ly():
    emblem = crescent(WH, -2.4, 0, 8.4, 2.2, 7.0) + star(WH, 6.0, 0, 3.6)
    return hs("#E70013", BK, "#239E46", w=(1, 2, 1)) + place(emblem, 0, 0, 2)


def _ma():
    pts = " ".join(
        f"{9.4 * math.cos(math.radians(-90 + i * 144)):.2f},{9.4 * math.sin(math.radians(-90 + i * 144)) + 0.8:.2f}"
        for i in range(5)
    )
    pentagram = [f'<polygon fill="none" stroke="#006233" stroke-width="1.6" stroke-linejoin="miter" points="{pts}"/>']
    return field("#C1272D") + place(pentagram, 0, 0, 1)


def _md():
    arms = e.eagle("#B07E1E", 0, 0, U) + e.shield("#CC092F", 0, 1.6, 7.6) + box("#003DA5", -3.04, 1.8, 6.08, 1.9)
    return vs("#003DA5", "#FFD200", "#CC092F") + place(arms, 0, 0, 2)


def _me():
    gold = "#D3AE3B"
    out = field(gold) + disc("#C40308", C, C, 9.6)
    return out + place(e.eagle(gold, 0, 0, U, heads=2), 0, 0, 1)


def _mh():
    blue, orange = "#003893", "#DD7500"
    out = field(blue) + poly(orange, (0, H), (W, 1.4), (W, 5.2)) + poly(WH, (0, H), (W, -1), (W, 1.4))
    emblem = star(WH, 0, 0, 7.6, 24, inner=0.55) + star(WH, 0, 0, 10, 4, inner=0.18)
    return out + place(emblem, -2, -2, 2)


def _mk():
    red, yel = "#D20000", "#FFE600"
    out = field(red)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        ex, ey = C + 30 * math.cos(a), C + 30 * math.sin(a)
        px, py = -math.sin(a), math.cos(a)
        out += poly(yel, (C, C), (ex + px * 3.6, ey + py * 3.6), (ex - px * 3.6, ey - py * 3.6))
    return out + place(disc(red, 0, 0, 10) + disc(yel, 0, 0, 8.1), 0, 0, 2)


def _mn():
    red, blue, gold = "#C4272F", "#015197", "#F9CF02"
    soyombo = poly(gold, (0, -10), (1.1, -8.6), (0, -7.2), (-1.1, -8.6)) + disc(gold, 0, -5.4, 1.4)
    soyombo += crescent(gold, 0, -3.6, 2.0, 0, 1.7, dy=-0.9)
    soyombo += poly(gold, (-2.2, -1.4), (2.2, -1.4), (0, -0.2)) + box(gold, -2.2, 0.4, 4.4, 0.9)
    soyombo += disc(gold, 0, 3.4, 2.0) + box(gold, -2.2, 6.0, 4.4, 0.9) + poly(gold, (-2.2, 8.4), (2.2, 8.4), (0, 7.2))
    soyombo += box(gold, -3.8, -1.4, 1.1, 9.8) + box(gold, 2.7, -1.4, 1.1, 9.8)
    return vs(red, blue, red) + place(soyombo, -3, 0, 1)


def _mo():
    green, gold = "#00785E", "#FBD116"
    out = star(gold, 0, -8.6, 2.0)
    for dx, dy in ((-4.4, -7.2), (4.4, -7.2), (-7.4, -4.4), (7.4, -4.4)):
        out += star(gold, dx, dy, 1.3)
    out += path(WH, "M0 3.2C-1.8 1.2 -1.6 -1.6 0 -3.2C1.6 -1.6 1.8 1.2 0 3.2Z")
    for s in (-1, 1):
        out += path(
            WH,
            f"M{s * -0.5} 3.2C{s * -4.2} 2.6 {s * -5.2} 0.2 {s * -5.2} -1.4C{s * -2.8} -0.6 {s * -1.2} 1.2 {s * -0.5} 3.2Z",
        )
    out += box(WH, -6, 4.0, 12, 1.0) + box(WH, -4.6, 5.6, 9.2, 0.9) + box(WH, -3.2, 7.1, 6.4, 0.9)
    return field(green) + place(out, 0, 0, 1)


def _mp():
    blue = "#0071BC"
    seal = e.wreath("#7AC36A", 0, 0, 8.8, 2.0) + ring("#F2C200", 0, 0, 7.0, 0.6)
    seal += poly("#9E9E9E", (-1.8, 7.6), (1.8, 7.6), (1.2, 0), (2.8, -2), (-2.8, -2), (-1.2, 0))
    return field(blue) + place(seal + star(WH, 0, -1, 4.6), 0, 0, 1)


def _mr():
    red, green, gold = "#D01C1F", "#00A95C", "#FFD700"
    emblem = crescent(gold, 0, 1, 9.0, 0, 8.2, dy=-3.0) + star(gold, 0, -3.4, 3.2)
    return hs(red, green, red, w=(3, 14, 3)) + place(emblem, 0, 0, 1)


def _ms():
    badge = e.shield("#2E8540", 0, 0, U) + box("#00A2DD", -8, -10, 16, 12.8)
    badge += box("#8B4513", 3.0, -7.4, 1.4, 10.2) + box("#8B4513", 0.4, -4.8, 6.6, 1.4)
    badge += box("#2E8540", -4.6, -4.4, 3.2, 7.2) + disc("#2E8540", -3.0, -6.2, 1.4)
    return blue_ensign(place(badge, 2, 0, 2))


def _mt():
    red, grey = "#CF142B", "#A9A9A9"
    george = box(red, -2.6, -10, 5.2, 20) + box(red, -10, -2.6, 20, 5.2)
    george += box(grey, -1.7, -9.1, 3.4, 18.2) + box(grey, -9.1, -1.7, 18.2, 3.4)
    return vs(WH, red) + place(george, -2, -2, 3)


def _mw():
    red = "#CE1126"
    out = hs(BK, red, "#339E35")
    half = sun(red, C, H / 3, 3.0, 31, 5.6, rot=-90)
    return [
        *out,
        f'<clipPath id="mw-sun"><rect width="{W:g}" height="{H / 3:.2f}"/></clipPath>',
        f'<g clip-path="url(#mw-sun)">{"".join(half)}</g>',
    ]


def _mx():
    green, red, brown = "#006847", "#CE1126", "#8C5A2B"
    arms = e.wreath(green, 0, 1.4, 7.8, 1.6)
    arms += poly("#3B8A3B", (-3.4, 6.6), (3.4, 6.6), (2.4, 3.2), (-2.4, 3.2))
    arms += e.eagle(brown, 0, -2.2, 13)
    return vs(green, WH, red) + place(arms, 0, 0, 2)


def _my():
    blue, yel = "#010066", "#FFCC00"
    out = hs(*(["#CC0001", WH] * 7))
    emblem = crescent(yel, -3.0, 0, 7.0, 2.2, 5.9) + star(yel, 5.0, 0, 4.4, 14, inner=0.5)
    return out + box(blue, 0, 0, C, H * 8 / 14) + place(emblem, -2, -2, 2)


def _mz():
    green, yel, red = "#009739", "#FCE100", "#D21034"
    out = hs(green, WH, BK, WH, yel, w=(6, 1, 6, 1, 6)) + hoist_triangle(red, C)
    emblem = star(yel, 0, 0, 10) + box(WH, -3.4, -1.0, 6.8, 4.2)
    emblem += band(BK, -5.0, -5.0, 5.0, 5.0, 1.2) + band(BK, 5.0, -5.0, -5.0, 5.0, 1.2)
    return out + place(emblem, -2, 0, 2)


FLAGS = {
    "je": _je,
    "jm": _jm,
    "jo": _jo,
    "jp": lambda: field(WH) + place(disc("#BC002D", 0, 0, 10), 0, 0, 1),
    "ke": _ke,
    "kg": _kg,
    "kh": _kh,
    "ki": _ki,
    "km": _km,
    "kn": _kn,
    "kp": _kp,
    "kr": _kr,
    "kw": lambda: (
        hs("#007A3D", WH, "#CE1126") + poly(BK, (0, 0), (position(-2), H / 3), (position(-2), 2 * H / 3), (0, H))
    ),
    "ky": _ky,
    "kz": _kz,
    "la": lambda: hs("#CE1126", "#002868", "#CE1126", w=(1, 2, 1)) + place(disc(WH, 0, 0, 10), 0, 0, 2),
    "lb": lambda: hs("#ED1C24", WH, "#ED1C24", w=(1, 2, 1)) + place(e.tree("#00A651", 0, 0, 16), 0, 0, 1),
    "lc": _lc,
    "li": lambda: hs("#002B7F", "#CE1126") + place(e.crown("#FFD83D", 0, 0, U), -2, -2, 3),
    "lk": _lk,
    "lr": _lr,
    "ls": _ls,
    "lt": lambda: hs("#FDB913", "#006A44", "#C1272D"),
    "lu": lambda: hs("#ED2939", WH, "#00A1DE"),
    "lv": lambda: hs("#9E3039", WH, "#9E3039", w=(2, 1, 2)),
    "ly": _ly,
    "ma": _ma,
    "mc": lambda: hs("#CE1126", WH),
    "md": _md,
    "me": _me,
    "mg": lambda: hs("#FC3D32", "#007E3A") + box(WH, 0, 0, position(-2), H),
    "mh": _mh,
    "mk": _mk,
    "ml": lambda: vs("#14B53A", "#FCD116", "#CE1126"),
    "mm": lambda: hs("#FECB00", "#34B233", "#EA2839") + place(star(WH, 0, 0, 10), 0, 0, 1),
    "mn": _mn,
    "mo": _mo,
    "mp": _mp,
    "mr": _mr,
    "ms": _ms,
    "mt": _mt,
    "mu": lambda: hs("#EA2839", "#1A206D", "#FFD500", "#00A551"),
    "mv": lambda: (
        field("#D21034")
        + box("#007E3A", position(-3), position(-3), position(3) - position(-3), position(3) - position(-3))
        + place(crescent(WH, 0, 0, 10, 3.4, 8.6), 0, 0, 2)
    ),
    "mw": _mw,
    "mx": _mx,
    "my": _my,
    "mz": _mz,
}
