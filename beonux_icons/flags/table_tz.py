"""Flags T to Z, and the flags that are not countries, composed in the circle (docs/FLAGS.md)."""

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
    recentre,
    ring,
    saltire,
    star,
    stars_ring,
    sun,
    vs,
)
from .golden import SECTION, C, place, position, size

WH, BK = "#FFFFFF", "#000000"
U = 20  # an emblem's box: drawn centred on (0, 0), 20 units across (golden.place)


def _tc():
    badge = e.shield("#FFD100", 0, 0, U) + disc("#F4A6B7", -3.2, -3.4, 2.4)
    badge += box("#E86B1F", 1.8, -6.4, 2.6, 6.2) + box("#3A8E3A", -1.0, 0.6, 2.0, 6.6)
    badge += box("#3A8E3A", -3.4, 1.8, 2.4, 1.4) + box("#3A8E3A", 1.0, 2.8, 2.4, 1.4)
    return blue_ensign(place(badge, 2, 0, 2))


def _tf():
    blue, red = "#002395", "#ED2939"
    out = field(blue) + box(WH, 0, 0, C, C) + canton(vs(blue, WH, red), 0, 0, (C - 1.2) / W)
    arc = []
    for i in range(5):
        a = math.radians(200 + i * 35)
        arc += star(WH, 8 * math.cos(a), 2 + 8 * math.sin(a), 1.9)
    return out + place(arc, 2, 1, 2)


def _tg():
    green, yel = "#006A4E", "#FFCE00"
    out = hs(green, yel, green, yel, green) + box("#D21034", 0, 0, H * 0.6, H * 0.6)
    return out + place(star(WH, 0, 0, 10), -2, -2, 2)


def _tj():
    gold = "#F8C300"
    emblem = e.crown(gold, 0, 2.6, 9)
    for i in range(7):
        a = math.radians(198 + i * 24)
        emblem += star(gold, 7.4 * math.cos(a), 3 + 7.4 * math.sin(a), 1.4)
    return hs("#CC0000", WH, "#006600", w=(2, 3, 2)) + place(emblem, 0, 0, 2)


def _tk():
    blue, yel = "#00247D", "#FED100"
    out = field(blue) + place(e.southern_cross(WH, 0, 0, 24, k=5, small=False), -1, -1, 1)
    hull = [f'<path fill="{yel}" d="M-10 2.4Q0 8.4 10 -0.2L8.4 4Q0 11 -10 2.4Z"/>']
    return out + place(hull, 1, 1, 1)


def _tl():
    red, yel = "#DC241F", "#FFC726"
    out = field(red) + hoist_triangle(yel, position(1)) + hoist_triangle(BK, SECTION)
    return out + place(star(WH, 0, 0, 10), -3, 0, 3, turn=-30)


def _tm():
    green, red, gold = "#00843D", "#D22630", "#F2A900"
    out = field(green) + box(red, position(-3), 0, size(2), H)
    mid = position(-3) + size(2) / 2
    for i in range(5):
        y = 3.4 + i * 3.8
        out += poly(gold, (mid, y - 1.6), (mid + 1.4, y), (mid, y + 1.6), (mid - 1.4, y))
    emblem = crescent(WH, -4, 0, 7.4, 2.6, 6.2)
    for dx, dy in ((2.4, -5), (5.4, -3), (6.6, 0.2), (5.4, 3.4), (2.4, 5.4)):
        emblem += star(WH, dx, dy, 1.6)
    return out + place(emblem, 1, -2, 2)


def _tn():
    red = "#E70013"
    emblem = disc(WH, 0, 0, 10) + crescent(red, -0.8, 0, 7.4, 2.0, 6.0) + star(red, 2.4, 0, 4.0, rot=-18)
    return field(red) + place(emblem, 0, 0, 1)


def _tr():
    G = 27.2  # the flag height in the emblem's units, from the construction sheet
    x0 = -0.1175 * G
    emblem = crescent(WH, x0, 0, 0.25 * G, 0.0625 * G, 0.2 * G)
    emblem += star(WH, x0 + 0.36 * G, 0, 0.125 * G, rot=-90)
    return field("#E30A17") + place(emblem, -1, 0, 1)


def _tv():
    sky, yel = "#009FCA", "#FFCE00"
    out = field(sky) + canton(union())
    stars: list[str] = []
    for x, y in (
        (18.2, 19.6),
        (20.4, 17.2),
        (22.2, 20.8),
        (24.6, 14.2),
        (25.4, 18.8),
        (27.6, 11.2),
        (28.8, 15.2),
        (29.2, 4.4),
        (30.0, 8.2),
    ):
        stars += star(yel, x, y, 1.6)
    return out + place(recentre(stars, 24.2, 12.6, 9.8), 1, 0, 1)


def _tw():
    blue = "#000095"
    emblem = sun(WH, 0, 0, 5.2, 12, 9.4) + ring(blue, 0, 0, 5.0, 0.9)
    return field("#FE0000") + box(blue, 0, 0, C, C) + place(emblem, -2, -2, 2)


def _tz():
    green, blue, yel = "#1EB53A", "#00A3DD", "#FCD116"
    out = poly(green, (0, 0), (W, 0), (0, H)) + poly(blue, (W, 0), (W, H), (0, H))
    return out + band(yel, 0, H, W, 0, 6.8) + band(BK, 0, H, W, 0, 4.8)


def _ug():
    crane = disc(WH, 0, 0, 10) + poly("#9CA69C", (-6, 3), (0.4, -3.4), (4.2, -2.6), (2, 3.6))
    crane += band("#9CA69C", 0.8, -2.6, 2.4, -6.8, 1.6) + disc("#9CA69C", 2.6, -7.2, 1.5)
    crane += disc("#FCDC04", 1.4, -8.6, 1.2) + disc("#D90000", 3.6, -6.2, 0.8)
    crane += poly("#9CA69C", (3.8, -7.8), (6.2, -7.2), (3.8, -6.6))
    crane += box(BK, -1.2, 2.8, 0.9, 6.0) + box(BK, 0.8, 2.8, 0.9, 6.0)
    return hs(BK, "#FCDC04", "#D90000", BK, "#FCDC04", "#D90000") + place(crane, 0, 0, 2)


def _us():
    red, blue = "#B22234", "#3C3B6E"
    out = hs(*([red, WH] * 6 + [red]))
    ch = H * 7 / 13
    out += box(blue, 0, 0, C, ch)
    for row in range(5):
        cols = 4 if row % 2 == 0 else 3
        for col in range(cols):
            x = C * (col * 2 + 1 + (row % 2)) / 8
            y = ch * (row + 0.75) / 5.5
            if math.hypot(x - C, y - C) + 1.0 <= 10.2:
                out += star(WH, x, y, 0.85)
    return out


def _uy():
    blue = "#0038A8"
    s = H * 5 / 9
    out = hs(*([WH, blue] * 4 + [WH])) + box(WH, 0, 0, s, s)
    return out + place(sun("#FCD116", 0, 0, 4.8, 16, 10), -2, -2, 2)


def _uz():
    blue, red, green = "#0099B5", "#CE1126", "#1EB53A"
    out = hs(blue, red, WH, red, green, w=(31, 1, 30, 1, 31))
    emblem = crescent(WH, -5.6, 0, 4.4, 1.5, 3.7)
    for i, row in enumerate((3, 4, 5)):
        for j in range(row):
            emblem += star(WH, 9.0 - j * 2.6, -3.0 + i * 3.0, 1.2)
    return out + place(emblem, 0, -3, 2)


def _va():
    yel, gold, silver = "#FFE000", "#D4A017", "#B4B4B4"
    emblem = band(gold, -7.6, 9.4, 7.6, -2.6, 2.8) + band(silver, -7.6, -2.6, 7.6, 9.4, 2.8)
    emblem += poly(silver, (-4.6, -0.8), (4.6, -0.8), (3.6, -8), (0, -10), (-3.6, -8))
    emblem += box(gold, -4.2, -6.4, 8.4, 1.4) + box(gold, -4.4, -3.6, 8.8, 1.4)
    return vs(yel, WH) + place(emblem, 2, 0, 2)


def _vc():
    green = "#009E60"
    emblem: list[str] = []
    for dx, dy in ((-4.4, -3.8), (4.4, -3.8), (0, 4.0)):
        emblem += poly(green, (dx, dy - 5.6), (dx + 3.2, dy), (dx, dy + 5.6), (dx - 3.2, dy))
    return vs("#0072C6", "#FCD116", green, w=(1, 2, 1)) + place(emblem, 0, 0, 2)


def _ve():
    arc: list[str] = []
    for i in range(8):
        a = math.radians(200 + i * 20)
        arc += star(WH, 9 * math.cos(a), 6 + 9 * math.sin(a), 1.5)
    return hs("#FFCC00", "#00247D", "#CF142B") + place(arc, 0, 0, 1)


def _vg():
    badge = e.shield("#00A650", 0, 0, U) + box(WH, -1.2, -4.6, 2.4, 9.4) + disc(WH, 0, -6.2, 1.8)
    badge += [d for dx in (-4.8, 4.8) for dy in (-3.6, 0, 3.6) for d in disc("#F2C200", dx, dy, 1.0)]
    return blue_ensign(place(badge, 2, 0, 2))


def _vi():
    emblem = e.eagle("#F2C200", 0, 0, U) + e.shield("#BF0A30", 0, 1.6, 8.4)
    emblem += box(WH, -1.0, -1.6, 0.9, 7.2) + box(WH, 1.1, -1.6, 0.9, 6.8) + box("#002868", -3.36, -2.6, 6.72, 2.6)
    return field(WH) + place(emblem, 0, 0, 1)


def _vu():
    red, green, yel = "#D21034", "#009543", "#FDCE12"
    pall = f"M-1 -1L{C} {C}L-1 {H + 1}M{C} {C}H{W + 1}"
    out = hs(red, green)
    out.append(f'<path fill="none" stroke="{yel}" stroke-width="4.6" stroke-linejoin="miter" d="{pall}"/>')
    out.append(f'<path fill="none" stroke="{BK}" stroke-width="3.2" stroke-linejoin="miter" d="{pall}"/>')
    out += poly(BK, (0, 1.6), (C - 1.6, C), (0, H - 1.6))
    tusk = [f'<path fill="none" stroke="{yel}" stroke-width="2.6" stroke-linecap="round" d="M5.4 -6A8 8 0 1 0 7.4 3"/>']
    tusk += band(green, -3.6, 3.6, 3.6, -3.6, 1.6) + band(green, -3.6, -3.6, 3.6, 3.6, 1.6)
    return out + place(tusk, -3, 0, 3)


def _ws():
    blue = "#002B7F"
    stars: list[str] = []
    for x, y, s in ((8, 2.2, 1.4), (5, 5.4, 1.3), (11, 4.6, 1.3), (8, 9.4, 1.5), (9.6, 6.6, 0.8)):
        stars += star(WH, x, y, s)
    return field("#CE1126") + box(blue, 0, 0, C, C) + place(recentre(stars, 8, 5.8, 5.2), -2, -2, 2)


def _za():
    red, blue, green, yel = "#E03C31", "#001489", "#007749", "#FFB81C"
    xc = SECTION
    pall = f"M-2 -2L{xc} {C}L-2 {H + 2}M{xc} {C}H{W + 1}"
    out = hs(red, blue)
    out.append(f'<path fill="none" stroke="{WH}" stroke-width="7.2" stroke-linejoin="miter" d="{pall}"/>')
    out.append(f'<path fill="none" stroke="{green}" stroke-width="4.4" stroke-linejoin="miter" d="{pall}"/>')
    return out + poly(yel, (0, 2.6), (xc - 2.9, C), (0, H - 2.6)) + poly(BK, (0, 4.4), (xc - 5.0, C), (0, H - 4.4))


def _zm():
    out = field("#198A00")
    for i, c in enumerate(("#DE2010", BK, "#EF7D00")):
        out += box(c, position(2) - 3.3 + i * 2.2, C, 2.2, H)
    return out + place(e.eagle("#EF7D00", 0, 0, U), 2, -2, 2)


def _zw():
    green, yel, red = "#319208", "#FFD200", "#DE2010"
    out = hs(green, yel, red, BK, red, yel, green)
    out += poly(BK, (0, -1), (C, C), (0, H + 1)) + poly(WH, (0, 0.6), (C - 1.6, C), (0, H - 0.6))
    return out + place(star(red, 0, 0, 10) + e.eagle(yel, 0, 0.6, 9), -3, 0, 3)


def _un():
    emblem = e.wreath(WH, 0, 0, 8.8, 1.8) + ring(WH, 0, 0, 5.6, 1.1) + ring(WH, 0, 0, 2.4, 1.1)
    emblem += box(WH, -0.55, -6.2, 1.1, 12.4) + box(WH, -6.2, -0.55, 12.4, 1.1)
    return field("#009EDB") + place(emblem, 0, 0, 1)


def _gb_wls():
    return hs(WH, "#00B140") + place(e.dragon("#D30731", 0, 0, U), 0, 0, 1)


def _es_pv():
    green = "#009B48"
    return field("#D52B1E") + saltire(green, 3.0) + box(WH, C - 1.5, 0, 3.0, H) + box(WH, 0, C - 1.5, W, 3.0)


def _to():
    cross = box("#C10000", -3, -9, 6, 18) + box("#C10000", -9, -3, 18, 6)
    return field("#C10000") + box(WH, 0, 0, C, C) + place(cross, -2, -2, 2)


FLAGS = {
    "tc": _tc,
    "td": lambda: vs("#002664", "#FECB00", "#C60C30"),
    "tf": _tf,
    "tg": _tg,
    "th": lambda: hs("#A51931", WH, "#2D2A4A", WH, "#A51931", w=(1, 1, 2, 1, 1)),
    "tj": _tj,
    "tk": _tk,
    "tl": _tl,
    "tm": _tm,
    "tn": _tn,
    "to": _to,
    "tr": _tr,
    "tt": lambda: field("#DA1A35") + band(WH, 0, 0, W, H, 8.0) + band(BK, 0, 0, W, H, 5.8),
    "tv": _tv,
    "tw": _tw,
    "tz": _tz,
    "ua": lambda: hs("#0057B7", "#FFD700"),
    "ug": _ug,
    "us": _us,
    "uy": _uy,
    "uz": _uz,
    "va": _va,
    "vc": _vc,
    "ve": _ve,
    "vg": _vg,
    "vi": _vi,
    "vn": lambda: field("#DA251D") + place(star("#FFFF00", 0, 0, 10), 0, 0, 1),
    "vu": _vu,
    "ws": _ws,
    "ye": lambda: hs("#CE1126", WH, BK),
    "za": _za,
    "zm": _zm,
    "zw": _zw,
    "eu": lambda: field("#003399") + place(stars_ring("#FFCC00", 0, 0, 8.4, 12, 1.6), 0, 0, 1),
    "un": _un,
    "gb-eng": lambda: field(WH) + box("#CE1124", C - 2.2, 0, 4.4, H) + box("#CE1124", 0, C - 2.2, W, 4.4),
    "gb-sct": lambda: field("#005EB8") + saltire(WH, H / 5),
    "gb-wls": _gb_wls,
    "es-ct": lambda: hs(*(["#FCDD09", "#DA121A"] * 4 + ["#FCDD09"])),
    "es-pv": _es_pv,
    "es-ga": lambda: field(WH) + band("#0099CC", 0, 0, W, H, 4.4),
}
