"""Flags A to C, each from its construction sheet (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import FLY_X, FLY_Y, blue_ensign, red_ensign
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
    path,
    poly,
    star,
    stars_ring,
    sun,
    turn,
    vs,
)

WH, BK = "#FFFFFF", "#000000"


def _ag():
    """The sun rises from the black into the blue."""
    red, blk, blu, yel = "#CE1126", BK, "#0072C6", "#FCD116"
    y1, y2 = H * 0.42, H * 0.6
    x1, x2 = W / 2 * y1 / H, W / 2 * y2 / H
    out = field(red) + poly(WH, (0, 0), (W, 0), (W / 2, H))
    out += poly(blk, (0, 0), (W, 0), (W - x1, y1), (x1, y1))
    out += sun(yel, W / 2, y1, 2.8, 16, 5.6)
    return out + poly(blu, (x1, y1), (W - x1, y1), (W - x2, y2), (x2, y2))


def _ao():
    red, yel = "#CC092F", "#FFCB00"
    cx, cy = W / 2, H / 2
    arc = f"M{cx + 4.6} {cy - 3.2}A5.6 5.6 0 1 1 {cx - 3.8} {cy + 4.4}"
    out = hs(red, BK)
    out.append(f'<path fill="none" stroke="{yel}" stroke-width="1.5" d="{arc}"/>')
    out += band(yel, cx - 4.4, cy + 3.4, cx + 3.2, cy - 2.2, 1.3)
    return out + star(yel, cx - 1.2, cy - 2.2, 2.0)


def _aq():
    blue = "#3A7DCE"
    d = (
        "M10 9.5L12.5 7.6L15 8.2L16.5 6.8L19.4 7.6L21.6 9.2L22.4 11.6L21.4 13.4L22 15.4L19.6 16.8"
        "L16.4 16.2L14.6 17.4L12 16.6L10.6 14.6L12.2 13.2L10.4 12Z"
    )
    return field(blue) + path(WH, d)


def _ar():
    sky, gold = "#74ACDF", "#F6B40E"
    return hs(sky, WH, sky) + sun(gold, W / 2, H / 2, 1.9, 16, 3.6) + disc("#85340A", W / 2, H / 2, 0.2)


def _as():
    blue, red, brown = "#002B7F", "#BF0A30", "#A6573B"
    out = field(blue) + poly(red, (W, 0), (0, H / 2), (W, H)) + poly(WH, (W, 1.6), (3.2, H / 2), (W, H - 1.6))
    return out + e.eagle(brown, W * 0.7, H / 2, 7.5)


def _au():
    return blue_ensign(
        star(WH, W / 4, H * 0.75, 3.6, 7, inner=0.44),
        e.southern_cross(WH, FLY_X, FLY_Y, H),
    )


def _aw():
    blue, yel, red = "#418FDE", "#FBE122", "#EF3340"
    out = field(blue) + box(yel, 0, H * 0.667, W, H / 18) + box(yel, 0, H * 0.778, W, H / 18)
    return out + star(WH, 5.4, 5.4, 4.8, 4, inner=0.28) + star(red, 5.4, 5.4, 4.0, 4, inner=0.24)


def _ax():
    blue, yel, red = "#0064AD", "#FFD300", "#DA0E15"
    return e_nordic(blue, (yel, H * 5 / 17), (red, H * 3 / 17), x=W * 8 / 26)


def e_nordic(ground: str, *crosses: tuple[str, float], x: float) -> list[str]:
    """A Nordic cross with its upright at x."""
    out = field(ground)
    for c, t in crosses:
        out += box(c, x - t / 2, 0, t, H) + box(c, 0, H / 2 - t / 2, W, t)
    return out


def _az():
    blue, red, green = "#00B5E2", "#EF3340", "#509E2F"
    out = hs(blue, red, green) + crescent(WH, W / 2 - 0.9, H / 2, 3.0, 0.75, 2.5)
    return out + star(WH, W / 2 + 2.6, H / 2, 1.3, 8, inner=0.5)


def _ba():
    blue, yel = "#002395", "#FECB00"
    out = field(blue) + poly(yel, (W * 0.265, 0), (W * 0.765, 0), (W * 0.765, H))
    for i in range(-1, 9):
        t = i / 8
        out += star(WH, W * 0.2 + t * W * 0.5, t * H, 1.4)
    return out


def _bb():
    ultra, gold = "#00267F", "#FFC726"
    cx, cy = W / 2, H / 2
    trident = [
        (-0.5, 5.5),
        (-0.5, 1),
        (-3.2, 0.6),
        (-4.2, -4.6),
        (-3.2, -3.4),
        (-2.6, -0.6),
        (-0.5, -0.6),
        (-0.6, -4.2),
        (0, -6),
        (0.6, -4.2),
        (0.5, -0.6),
        (2.6, -0.6),
        (3.2, -3.4),
        (4.2, -4.6),
        (3.2, 0.6),
        (0.5, 1),
        (0.5, 5.5),
    ]
    return vs(ultra, gold, ultra) + poly(BK, *[(cx + x * 0.95, cy + y * 0.95) for x, y in trident])


def _bh():
    red = "#CE1126"
    teeth = [(0, 0), (W * 0.25, 0)]
    for i in range(5):
        y0 = H * i / 5
        teeth += [(W * 0.4, y0 + H / 10), (W * 0.25, y0 + H / 5)]
    return field(red) + poly(WH, *teeth, (0, H))


def _bi():
    red, green = "#CE1126", "#1EB53A"
    out = field(green) + poly(red, (0, 0), (W, 0), (W / 2, H / 2)) + poly(red, (0, H), (W, H), (W / 2, H / 2))
    out += [f'<path stroke="{WH}" stroke-width="3.2" d="M0 0L{W} {H}M0 {H}L{W} 0"/>']
    out += disc(WH, W / 2, H / 2, 6.6)
    for dx, dy in ((0, -2.4), (-2.1, 1.3), (2.1, 1.3)):
        out += star(red, W / 2 + dx, H / 2 + dy, 1.75, 6) + star("#1EB53A", W / 2 + dx, H / 2 + dy, 1.2, 6)
        out += star(red, W / 2 + dx, H / 2 + dy, 1.0, 6)
    return out


def _bm():
    return red_ensign(e.shield(WH, FLY_X, FLY_Y, 9) + e.beast("#C8102E", FLY_X, FLY_Y - 1.2, 4.4))


def _bn():
    yel, red = "#F7E017", "#CF1126"
    out = field(yel) + band(WH, 0, H * 0.25, W, H * 0.75, 3.4) + band(BK, 0, H * 0.4, W, H * 0.9, 2.6)
    out += crescent(red, W / 2, H / 2 + 1, 4.2, 0, 3.6, dy=-1.4)
    return (
        out
        + box(red, W / 2 - 0.5, H / 2 - 4.6, 1, 6)
        + poly(red, (W / 2 - 3, H / 2 - 4.6), (W / 2 + 3, H / 2 - 4.6), (W / 2, H / 2 - 6.4))
    )


def _br():
    green, yel, blue = "#009C3B", "#FFDF00", "#002776"
    cx, cy, r = W / 2, H / 2, 5.25
    out = field(green) + poly(yel, (W * 0.085, cy), (cx, H * 0.085 * 1.4), (W * 0.915, cy), (cx, H - H * 0.085 * 1.4))
    out += disc(blue, cx, cy, r)
    arc = f"M{cx - r} {cy - 0.6}Q{cx} {cy - 3.4} {cx + r} {cy + 1.6}"
    out.append(f'<path fill="none" stroke="{WH}" stroke-width="0.95" d="{arc}"/>')
    for dx, dy in ((-2.2, 1.8), (0.6, 2.8), (2.4, 1.2), (1.0, 0.6), (-0.4, 3.9), (3.0, 3.1)):
        out += disc(WH, cx + dx, cy + dy, 0.35)
    return out


def _bs():
    aqua, gold = "#00778B", "#FFC72C"
    return hs(aqua, gold, aqua) + hoist_triangle(BK, W * 0.433)


def _bt():
    yel, orange = "#FFD520", "#FF4E12"
    out = poly(yel, (0, 0), (W, 0), (0, H)) + poly(orange, (W, 0), (W, H), (0, H))
    return out + turn(e.dragon(WH, W / 2, H / 2, 12), -math.degrees(math.atan2(H, W)) * 0.6, W / 2, H / 2)


def _bw():
    sky = "#75AADB"
    return hs(sky, WH, BK, WH, sky, w=(9, 1, 4, 1, 9))


def _by():
    red, green = "#C8313E", "#4AA657"
    out = hs(red, green, w=(2, 1)) + box(WH, 0, 0, W * 0.11, H)
    for i in range(6):
        y = H * (i + 0.5) / 6
        out += poly(red, (W * 0.055, y - 1.6), (W * 0.1, y), (W * 0.055, y + 1.6), (W * 0.01, y))
    return out


def _bz():
    blue, red, green = "#171696", "#D90F19", "#2F8A3B"
    out = hs(red, blue, red, w=(1, 8, 1)) + disc(WH, W / 2, H / 2, 6.4)
    return out + e.wreath(green, W / 2, H / 2, 5.4, 1.0) + e.shield(blue, W / 2, H / 2 - 0.4, 5.4)


def _ca():
    red = "#D80621"
    return vs(red, WH, red, w=(1, 2, 1)) + e.leaf(red, W / 2, H / 2, 13.5)


def _cc():
    green, yel = "#008000", "#FFE000"
    out = field(green) + e.southern_cross(yel, W * 0.79, H / 2, H * 0.95, k=7, small=True)
    out += disc(yel, 6.4, 6.4, 4.4) + e.palm(green, 6.4, 6.6, 6.2)
    return out + crescent(yel, W * 0.5, H / 2, 2.6, 0.9, 2.2)


def _cd():
    sky, yel, red = "#007FFF", "#F7D618", "#CE1021"
    out = field(sky) + band(yel, 0, H * 1.15, W, -H * 0.15, 7.2) + band(red, 0, H * 1.15, W, -H * 0.15, 5.0)
    return out + star(yel, W * 0.15, H * 0.2, 3.4)


def _cf():
    blue, green, yel, red = "#003082", "#289728", "#FFCE00", "#D21034"
    out = hs(blue, WH, green, yel) + box(red, W * 0.4375, 0, W * 0.125, H)
    return out + star(yel, W * 0.15, H * 0.125, 2.2)


def _cg():
    green, yel, red = "#009543", "#FBDE4A", "#DC241F"
    return (
        poly(green, (0, 0), (W * 0.65, 0), (0, H))
        + poly(red, (W, 0), (W, H), (W * 0.35, H))
        + poly(yel, (W * 0.65, 0), (W, 0), (W * 0.35, H), (0, H))
    )


def _ch():
    red = "#DA291C"
    s = H / 32
    return (
        field(red)
        + box(WH, W / 2 - 3 * s, H / 2 - 10 * s, 6 * s, 20 * s)
        + box(WH, W / 2 - 10 * s, H / 2 - 3 * s, 20 * s, 6 * s)
    )


def _ci():
    return vs("#F77F00", WH, "#009E60")


def _ck():
    return blue_ensign(stars_ring(WH, FLY_X, FLY_Y, 5.6, 15, 0.9))


def _cl():
    blue, red = "#0039A6", "#D52B1E"
    return hs(WH, red) + box(blue, 0, 0, W / 3, H / 2) + star(WH, W / 6, H / 4, 3.0)


def _cm():
    green, red, yel = "#007A5E", "#CE1126", "#FCD116"
    return vs(green, red, yel) + star(yel, W / 2, H / 2, 4.2)


def _cn():
    red, yel = "#EE1C25", "#FFFF00"
    sx, sy = W / 30, H / 20
    out = field(red) + star(yel, 5 * sx, 5 * sy, 3 * sy)
    for x, y in ((10, 2), (12, 4), (12, 7), (10, 9)):
        rot = math.degrees(math.atan2(5 - y, 5 - x)) + 90
        out += star(yel, x * sx, y * sy, sy, rot=rot)
    return out


def _co():
    return hs("#FCD116", "#003893", "#CE1126", w=(2, 1, 1))


def _cr():
    blue, red = "#002B7F", "#CE1126"
    return hs(blue, WH, red, WH, blue, w=(1, 1, 2, 1, 1))


def _cu():
    blue, red = "#002A8F", "#CF142B"
    return hs(blue, WH, blue, WH, blue) + hoist_triangle(red, W * 0.433) + star(WH, W * 0.144, H / 2, 3.4)


def _cv():
    blue, red, yel = "#003893", "#CF2027", "#F7D116"
    out = hs(blue, WH, red, WH, blue, w=(6, 1, 1, 1, 3))
    return out + stars_ring(yel, W * 0.375, H * 0.625, 4.6, 10, 0.95)


def _cw():
    blue, yel = "#002B7F", "#F9E814"
    out = hs(blue, yel, blue, w=(5, 1, 2))
    return out + star(WH, W * 0.111 * 1.0 + 1.8, H * 0.15 + 1.2, 1.7) + star(WH, W * 0.24 + 1.6, H * 0.3 + 1.6, 2.1)


def _cx():
    blue, green, yel = "#0021AD", "#1C8A42", "#FFC639"
    out = poly(green, (0, 0), (W, 0), (W, H)) + poly(blue, (0, 0), (W, H), (0, H))
    out += e.southern_cross(WH, W * 0.22, H * 0.55, H * 0.82)
    out += disc(yel, W / 2, H / 2, 3.6) + disc(green, W / 2 + 0.6, H / 2 + 0.4, 1.6)
    return out + poly(yel, (W * 0.62, H * 0.3), (W * 0.92, H * 0.12), (W * 0.8, H * 0.24), (W * 0.95, H * 0.3))


def _cy():
    copper, olive = "#D57800", "#4E5B31"
    d = "M9 10.6L13.2 9.4L17 9.8L22.4 7L24 7.4L20.4 10L19.8 12.2L16.4 13.4L12.6 12.4L10.4 12.6Z"
    out = field(WH) + path(copper, d)
    for sign in (-1, 1):
        x0 = W / 2 + sign * 0.6
        out.append(
            f'<path fill="none" stroke="{olive}" stroke-width="0.9" stroke-linecap="round" '
            f'd="M{x0} 18.4Q{W / 2 + sign * 5.6} 18 {W / 2 + sign * 7.2} 15"/>'
        )
    return out


def _cz():
    return hs(WH, "#D7141A") + hoist_triangle("#11457E", W / 2)


FLAGS = {
    "ad": lambda: (
        vs("#10069F", "#FEDD00", "#D50032", w=(8, 9, 8)) + e.quartered(W / 2, H / 2, 8.2, "#FEDD00", "#D50032")
    ),
    "ae": lambda: hs("#00732F", WH, BK) + box("#FF0000", 0, 0, W / 4, H),
    "af": lambda: (
        vs(BK, "#D32011", "#007A36") + e.wreath(WH, W / 2, H / 2, 4.6, 0.9) + e.shield(WH, W / 2, H / 2 - 0.4, 4.4)
    ),
    "ag": _ag,
    "ai": lambda: blue_ensign(
        e.shield(WH, FLY_X, FLY_Y, 9)
        + box("#00A2DD", FLY_X - 3.6, FLY_Y + 1.6, 7.2, 1.2)
        + [x for dx in (-1.6, 0, 1.6) for x in disc("#F36E1E", FLY_X + dx, FLY_Y - 1.6, 0.9)]
    ),
    "al": lambda: field("#E41E20") + e.eagle(BK, W / 2, H / 2 + 0.4, 15, heads=2),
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
    "bd": lambda: field("#006A4E") + disc("#F42A41", W * 0.45, H / 2, H / 3),
    "be": lambda: vs(BK, "#FAE042", "#ED2939"),
    "bf": lambda: hs("#EF2B2D", "#009E49") + star("#FCD116", W / 2, H / 2, 4.0),
    "bg": lambda: hs(WH, "#00966E", "#D62612"),
    "bh": _bh,
    "bi": _bi,
    "bj": lambda: hs("#FCD116", "#E8112D") + box("#008751", 0, 0, W * 0.4, H),
    "bm": _bm,
    "bn": _bn,
    "bo": lambda: hs("#D52B1E", "#F9E300", "#007934"),
    "br": _br,
    "bs": _bs,
    "bt": _bt,
    "bw": _bw,
    "by": _by,
    "bz": _bz,
    "ca": _ca,
    "cc": _cc,
    "cd": _cd,
    "cf": _cf,
    "cg": _cg,
    "ch": _ch,
    "ci": _ci,
    "ck": _ck,
    "cl": _cl,
    "cm": _cm,
    "cn": _cn,
    "co": _co,
    "cr": _cr,
    "cu": _cu,
    "cv": _cv,
    "cw": _cw,
    "cx": _cx,
    "cy": _cy,
    "cz": _cz,
}
