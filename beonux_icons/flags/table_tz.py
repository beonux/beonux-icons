"""Flags T to Z, and the flags that are not countries (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import FLY_X, FLY_Y, blue_ensign, canton, union
from .draw import (
    H,
    W,
    band,
    box,
    crescent,
    disc,
    field,
    hoist_triangle,
    hs,
    poly,
    ring,
    saltire,
    star,
    stars_ring,
    sun,
    vs,
)

WH, BK = "#FFFFFF", "#000000"


def _tc():
    badge = e.shield("#FFD100", FLY_X, FLY_Y + 0.6, 9.4) + disc("#F4A6B7", FLY_X - 1.2, FLY_Y - 1.6, 1.2)
    badge += box("#E86B1F", FLY_X + 0.6, FLY_Y - 2.8, 1.2, 2.8) + box("#3A8E3A", FLY_X - 0.3, FLY_Y + 0.8, 0.8, 3.4)
    return blue_ensign(badge)


def _tf():
    blue = "#002395"
    out = field(blue) + box(WH, 0, 0, W * 0.42, H * 0.42) + canton(vs("#002395", WH, "#ED2939"), 0.5, 0.5, 0.375)
    for i in range(5):
        a = math.radians(200 + i * 35)
        out += star(WH, W * 0.68 + 5.4 * math.cos(a), H * 0.55 + 5.4 * math.sin(a), 1.0)
    return out


def _tg():
    green, yel = "#006A4E", "#FFCE00"
    out = hs(green, yel, green, yel, green)
    return out + box("#D21034", 0, 0, H * 0.6, H * 0.6) + star(WH, H * 0.3, H * 0.3, 3.2)


def _tj():
    gold = "#F8C300"
    out = hs("#CC0000", WH, "#006600", w=(2, 3, 2)) + e.crown(gold, W / 2, H / 2 + 0.6, 3)
    for i in range(7):
        a = math.radians(200 + i * 23.3)
        out += star(gold, W / 2 + 3.6 * math.cos(a), H / 2 + 1 + 3.6 * math.sin(a), 0.6)
    return out


def _tk():
    blue, yel = "#00247D", "#FED100"
    out = field(blue) + e.southern_cross(WH, W * 0.16, H * 0.42, H * 0.7, k=5, small=False)
    hull = f"M{W * 0.3} {H * 0.72}Q{W * 0.62} {H * 0.88} {W * 0.92} {H * 0.6}L{W * 0.86} {H * 0.74}Q{W * 0.6} {H * 0.96} {W * 0.3} {H * 0.72}Z"
    return [*out, f'<path fill="{yel}" d="{hull}"/>']


def _tl():
    red, yel = "#DC241F", "#FFC726"
    out = field(red) + hoist_triangle(yel, W / 2) + hoist_triangle(BK, W / 3)
    return out + star(WH, W * 0.11, H / 2, 2.8, rot=-30)


def _tm():
    green, red = "#00843D", "#D22630"
    out = field(green) + box(red, W * 0.12, 0, W * 0.18, H)
    for i in range(5):
        y = H * (i + 0.5) / 5
        out += poly("#F2A900", (W * 0.21, y - 1.6), (W * 0.27, y), (W * 0.21, y + 1.6), (W * 0.15, y))
    out += crescent(WH, W * 0.42, H * 0.25, 2.8, 1.0, 2.4)
    return out + [
        s
        for dx, dy in ((2.8, -2), (4.2, -0.6), (4.2, 1.2), (2.8, 2.4), (5.6, 0.3))
        for s in star(WH, W * 0.42 + dx, H * 0.25 + dy, 0.6)
    ]


def _tn():
    red = "#E70013"
    out = field(red) + disc(WH, W / 2, H / 2, 6) + crescent(red, W / 2 - 0.4, H / 2, 4.4, 1.2, 3.6)
    return out + star(red, W / 2 + 1.4, H / 2, 2.4, rot=-18)


def _tr():
    out = field("#E30A17") + crescent(WH, W / 3, H / 2, H / 4, H / 16, H / 5)
    return out + star(WH, W / 3 + 0.36 * H, H / 2, H / 8, rot=-90)


def _tt():
    return field("#DA1A35") + band(WH, 0, 0, W, H, 8.4) + band(BK, 0, 0, W, H, 6.2)


def _tv():
    sky, yel = "#009FCA", "#FFCE00"
    out = field(sky) + canton(union())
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
        out += star(yel, x, y, 1.15)
    return out


def _tw():
    blue = "#000095"
    out = field("#FE0000") + box(blue, 0, 0, W / 2, H / 2) + sun(WH, W / 4, H / 4, 2.4, 12, 4.4)
    return out + ring(blue, W / 4, H / 4, 2.25, 0.4)


def _tz():
    green, blue, yel = "#1EB53A", "#00A3DD", "#FCD116"
    out = poly(green, (0, 0), (W, 0), (0, H)) + poly(blue, (W, 0), (W, H), (0, H))
    return out + band(yel, 0, H, W, 0, 7.4) + band(BK, 0, H, W, 0, 5.2)


def _ug():
    out = hs(BK, "#FCDC04", "#D90000", BK, "#FCDC04", "#D90000") + disc(WH, W / 2, H / 2, 5)
    body = poly(
        "#9CA69C",
        (W / 2 - 2.4, H / 2 + 0.6),
        (W / 2 + 0.6, H / 2 - 3),
        (W / 2 + 2.2, H / 2 - 2.4),
        (W / 2 + 1, H / 2 + 1.4),
    )
    legs = box(BK, W / 2 - 0.6, H / 2 + 1, 0.4, 3) + box(BK, W / 2 + 0.4, H / 2 + 1, 0.4, 3)
    return (
        out
        + body
        + legs
        + disc("#D90000", W / 2 + 1.4, H / 2 - 3.2, 0.6)
        + disc("#FCDC04", W / 2 + 1.0, H / 2 - 3.9, 0.6)
    )


def _us():
    red, blue = "#B22234", "#3C3B6E"
    out = hs(*([red, WH] * 6 + [red]))
    cw, ch = W * 0.4, H * 7 / 13
    out += box(blue, 0, 0, cw, ch)
    for row in range(9):
        cols = 6 if row % 2 == 0 else 5
        for col in range(cols):
            x = cw * (col * 2 + 1 + (row % 2)) / 12
            out += star(WH, x, ch * (row + 1) / 10, 0.48)
    return out


def _uy():
    blue = "#0038A8"
    out = hs(*([WH, blue] * 4 + [WH]))
    s = H * 5 / 9
    return out + box(WH, 0, 0, s, s) + sun("#FCD116", s / 2, s / 2, 2.0, 16, 4.2)


def _uz():
    blue, red, green = "#0099B5", "#CE1126", "#1EB53A"
    out = hs(blue, red, WH, red, green, w=(31, 1, 30, 1, 31)) + crescent(WH, 5.4, 4.0, 2.8, 1.0, 2.4)
    for i, row in enumerate((3, 4, 5)):
        for j in range(row):
            out += star(WH, 13.0 - j * 1.6, 2.2 + i * 1.6, 0.55)
    return out


def _va():
    yel, gold, silver = "#FFE000", "#D4A017", "#B4B4B4"
    cx, cy = W * 0.75, H * 0.58
    out = (
        vs(yel, WH)
        + band(gold, cx - 4, cy + 4, cx + 4, cy - 4, 1.0)
        + band(silver, cx - 4, cy - 4, cx + 4, cy + 4, 1.0)
    )
    out += poly(
        silver, (cx - 2.2, cy - 3), (cx + 2.2, cy - 3), (cx + 1.6, cy - 7.4), (cx, cy - 8.6), (cx - 1.6, cy - 7.4)
    )
    return out + box(gold, cx - 2, cy - 5.6, 4, 0.6) + box(gold, cx - 1.8, cy - 4.2, 3.6, 0.6)


def _vc():
    out = vs("#0072C6", "#FCD116", "#009E60", w=(1, 2, 1))
    for dx, dy in ((-2.6, -2.2), (2.6, -2.2), (0, 2.6)):
        out += poly(
            "#009E60",
            (W / 2 + dx, H / 2 + dy - 3),
            (W / 2 + dx + 1.8, H / 2 + dy),
            (W / 2 + dx, H / 2 + dy + 3),
            (W / 2 + dx - 1.8, H / 2 + dy),
        )
    return out


def _ve():
    out = hs("#FFCC00", "#00247D", "#CF142B")
    for i in range(8):
        a = math.radians(180 + 12 + i * (156 / 7))
        out += star(WH, W / 2 + 5 * math.cos(a), H * 0.62 + 5 * math.sin(a), 0.9)
    return out


def _vg():
    badge = (
        e.shield("#00A650", FLY_X, FLY_Y + 0.6, 9.4)
        + box(WH, FLY_X - 0.6, FLY_Y - 2.8, 1.2, 5)
        + disc(WH, FLY_X, FLY_Y - 3.4, 0.8)
    )
    return blue_ensign(
        badge + [d for dx in (-2.4, 2.4) for dy in (-2, 0, 2) for d in disc("#F2C200", FLY_X + dx, FLY_Y + dy, 0.45)]
    )


def _vi():
    out = field(WH) + e.eagle("#F2C200", W / 2, H / 2, 12)
    return out + e.shield("#002868", W / 2, H / 2 + 0.6, 4.4) + box("#BF0A30", W / 2 - 1.76, H / 2, 3.52, 2.4)


def _vu():
    red, green, yel = "#D21034", "#009543", "#FDCE12"
    out = hs(red, green)
    out += [
        f'<path fill="none" stroke="{yel}" stroke-width="5" stroke-linejoin="miter" d="M0 0L{W * 0.4} {H / 2}L0 {H}M{W * 0.4} {H / 2}H{W}"/>'
    ]
    out += [
        f'<path fill="none" stroke="{BK}" stroke-width="3.4" stroke-linejoin="miter" d="M-1 -1L{W * 0.4} {H / 2}L-1 {H + 1}M{W * 0.4} {H / 2}H{W}"/>'
    ]
    out += poly(BK, (0, 2.2), (W * 0.33, H / 2), (0, H - 2.2))
    return out + ring(yel, W * 0.12, H / 2, 2.4, 0.8) + band(yel, W * 0.08, H / 2 + 1.4, W * 0.17, H / 2 - 1.4, 0.6)


def _ws():
    blue = "#002B7F"
    out = field("#CE1126") + box(blue, 0, 0, W / 2, H / 2)
    for x, y, r in ((8, 2.2, 1.2), (5, 5.4, 1.1), (11, 4.6, 1.1), (8, 9.4, 1.3), (9.6, 6.6, 0.6)):
        out += star(WH, x, y, r)
    return out


def _za():
    red, blue, green, yel = "#E03C31", "#001489", "#007749", "#FFB81C"
    xc = W * 0.4
    pall = f"M-2 -1.5L{xc} {H / 2}L-2 {H + 1.5}M{xc} {H / 2}H{W + 1}"
    out = hs(red, blue)
    out += [f'<path fill="none" stroke="{WH}" stroke-width="8" stroke-linejoin="miter" d="{pall}"/>']
    out += [f'<path fill="none" stroke="{green}" stroke-width="4.8" stroke-linejoin="miter" d="{pall}"/>']
    return (
        out + poly(yel, (0, 3.0), (W * 0.31, H / 2), (0, H - 3.0)) + poly(BK, (0, 4.8), (W * 0.25, H / 2), (0, H - 4.8))
    )


def _zm():
    green = "#198A00"
    out = field(green) + vs("#DE2010", BK, "#EF7D00") + []
    out = field(green) + box("#DE2010", W * 0.75, H * 0.375, W / 12, H * 0.625)
    out += box(BK, W * 0.75 + W / 12, H * 0.375, W / 12, H * 0.625) + box(
        "#EF7D00", W * 0.75 + W / 6, H * 0.375, W / 12, H * 0.625
    )
    return out + e.eagle("#EF7D00", W * 0.875, H * 0.2, 5.2)


def _zw():
    green, yel, red = "#319208", "#FFD200", "#DE2010"
    out = hs(green, yel, red, BK, red, yel, green)
    out += poly(BK, (0, 0), (W * 0.48, H / 2), (0, H)) + poly(WH, (0, 0.9), (W * 0.45, H / 2), (0, H - 0.9))
    return out + star(red, W * 0.15, H / 2, 3.4) + e.eagle(yel, W * 0.15, H / 2, 3.8)


def _un():
    blue = "#009EDB"
    cx, cy = W / 2, H / 2
    out = field(blue) + e.wreath(WH, cx, cy, 6.2, 1.1) + ring(WH, cx, cy, 4.2, 0.55) + ring(WH, cx, cy, 2.4, 0.5)
    out += box(WH, cx - 0.25, cy - 4.4, 0.5, 8.8) + box(WH, cx - 4.4, cy - 0.25, 8.8, 0.5)
    return out + band(WH, cx - 3, cy - 3, cx + 3, cy + 3, 0.45) + band(WH, cx - 3, cy + 3, cx + 3, cy - 3, 0.45)


def _gb_wls():
    return hs(WH, "#00B140") + e.dragon("#D30731", W / 2, H / 2 + 0.6, 17)


def _es_pv():
    green = "#009B48"
    return field("#D52B1E") + saltire(green, 3.0) + box(WH, W / 2 - 1.5, 0, 3.0, H) + box(WH, 0, H / 2 - 1.5, W, 3.0)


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
    "to": lambda: (
        field("#C10000")
        + box(WH, 0, 0, W * 0.42, H / 2)
        + box("#C10000", W * 0.21 - 1.1, 1.2, 2.2, 9.6)
        + box("#C10000", W * 0.21 - 4.2, 4.9, 8.4, 2.2)
    ),
    "tr": _tr,
    "tt": _tt,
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
    "vn": lambda: field("#DA251D") + star("#FFFF00", W / 2, H / 2, 7.2),
    "vu": _vu,
    "ws": _ws,
    "ye": lambda: hs("#CE1126", WH, BK),
    "za": _za,
    "zm": _zm,
    "zw": _zw,
    "eu": lambda: field("#003399") + stars_ring("#FFCC00", W / 2, H / 2, H / 3, 12, H / 18 * 1.05),
    "un": _un,
    "gb-eng": lambda: field(WH) + box("#CE1124", W / 2 - H / 10, 0, H / 5, H) + box("#CE1124", 0, H * 0.4, W, H / 5),
    "gb-sct": lambda: field("#005EB8") + saltire(WH, H / 5),
    "gb-wls": _gb_wls,
    "es-ct": lambda: hs(*(["#FCDD09", "#DA121A"] * 4 + ["#FCDD09"])),
    "es-pv": _es_pv,
    "es-ga": lambda: field(WH) + band("#0099CC", 0, 0, W, H, 4.4),
}
