"""Flags J to M, each from its construction sheet (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import FLY_X, FLY_Y, blue_ensign
from .draw import H, W, band, box, crescent, disc, field, hoist_triangle, hs, path, poly, ring, star, sun, turn, vs

WH, BK = "#FFFFFF", "#000000"
DIAG = math.degrees(math.atan2(H, W))


def _je():
    red = "#CF142B"
    out = [*field(WH), f'<path stroke="{red}" stroke-width="3" d="M0 0L{W} {H}M0 {H}L{W} 0"/>']
    return out + e.shield(red, W / 2, H * 0.3, 4.4) + e.crown("#F2C200", W / 2, H * 0.3 - 3.6, 2)


def _jm():
    gold, green = "#FED100", "#009B3A"
    out = field(BK) + poly(green, (0, 0), (W, 0), (W / 2, H / 2)) + poly(green, (0, H), (W, H), (W / 2, H / 2))
    return [*out, f'<path stroke="{gold}" stroke-width="3.2" d="M0 0L{W} {H}M0 {H}L{W} 0"/>']


def _jo():
    out = hs(BK, WH, "#007A3D") + hoist_triangle("#CE1126", W / 2)
    return out + star(WH, W * 0.18, H / 2, 2.2, 7, inner=0.5)


def _ke():
    red, green = "#BB0000", "#006600"
    out = hs(BK, WH, red, WH, green, w=(6, 1, 4, 1, 6))
    for sign in (-1, 1):
        out += band(WH, W / 2 - sign * 4, H / 2 - 9, W / 2 + sign * 4, H / 2 + 9, 0.6)
    out += [f'<ellipse fill="{red}" stroke="{BK}" stroke-width="0.6" cx="{W / 2}" cy="{H / 2}" rx="3.2" ry="7.2"/>']
    return (
        out
        + box(BK, W / 2 - 1.6, H / 2 - 4.6, 3.2, 1.2)
        + box(BK, W / 2 - 1.6, H / 2 + 3.4, 3.2, 1.2)
        + disc(WH, W / 2, H / 2, 0.7)
    )


def _kg():
    red, yel = "#E8112D", "#FFEF00"
    cx, cy = W / 2, H / 2
    out = field(red) + sun(yel, cx, cy, 3.6, 40, 6.4) + ring(red, cx, cy, 2.6, 0.8)
    for dx in (-0.9, 0.9):
        out.append(
            f'<path fill="none" stroke="{red}" stroke-width="0.5" d="M{cx - 2.2} {cy + dx * 1.2}Q{cx} {cy - dx * 1.6} {cx + 2.2} {cy + dx * 1.2}"/>'
        )
    return out


def _kh():
    blue, red = "#032EA1", "#E00025"
    cx, base = W / 2, H * 0.68
    out = hs(blue, red, blue, w=(1, 2, 1)) + box(WH, cx - 6.4, base - 1, 12.8, 1)
    out += box(WH, cx - 5.4, base - 3.2, 10.8, 2.2)
    for x, h in ((-4.6, 3.4), (-2.4, 4.6), (0, 6.4), (2.4, 4.6), (4.6, 3.4)):
        out += poly(WH, (cx + x - 0.9, base - 3.2), (cx + x + 0.9, base - 3.2), (cx + x, base - 3.2 - h))
    return out


def _ki():
    red, blue, gold = "#CE1126", "#003F87", "#FCD116"
    out = hs(red, blue) + sun(gold, W / 2, H / 2, 3.4, 17, 6.6)
    for i in range(3):
        y = H / 2 + 1.6 + i * 3.6
        out += box(blue, 0, y - 1, W, 2.2)
        out.append(
            f'<path fill="none" stroke="{WH}" stroke-width="1.1" d="M0 {y}q2 -1.1 4 0t4 0t4 0t4 0t4 0t4 0t4 0t4 0"/>'
        )
    out = out[:2] + box(red, 0, 0, W, H / 2) + out[2:]
    return out + poly(
        gold, (W / 2 - 6.4, 4.6), (W / 2 - 1, 3), (W / 2 + 1, 4.2), (W / 2 + 6, 2.2), (W / 2 + 2, 5.4), (W / 2 - 1, 5)
    )


def _km():
    out = hs("#FFC61E", WH, "#CE1126", "#3A75C4") + hoist_triangle("#3D8E33", W / 2)
    out += crescent(WH, W * 0.14, H / 2, 4.2, 1.6, 3.6)
    for i in range(4):
        out += star(WH, W * 0.2, H / 2 - 2.7 + i * 1.8, 0.75)
    return out


def _kn():
    green, red, yel = "#009E49", "#CE1126", "#FCD116"
    out = poly(green, (0, 0), (W, 0), (0, H)) + poly(red, (W, 0), (W, H), (0, H))
    out += band(yel, 0, H, W, 0, 8.4) + band(BK, 0, H, W, 0, 5.6)
    for t in (0.36, 0.64):
        out += star(WH, W * t, H * (1 - t), 2.0, rot=-DIAG + 20)
    return out


def _kp():
    blue, red = "#024FA2", "#ED1C27"
    out = hs(blue, WH, red, WH, blue, w=(6, 1, 16, 1, 6))
    return out + disc(WH, W * 0.33, H / 2, 4.8) + star(red, W * 0.33, H / 2, 4.6)


def _trigram(kind: str, deg: float) -> list[str]:
    """Bars of a trigram 9.4 units out on the diagonal at `deg`; kind has 1 (solid) or 0 (broken) per bar."""
    out: list[str] = []
    for i, solid in enumerate(kind):
        y = -10.4 + i * 1.5
        if solid == "1":
            out += box(BK, -2.6, y, 5.2, 1.0)
        else:
            out += box(BK, -2.6, y, 2.35, 1.0) + box(BK, 0.25, y, 2.35, 1.0)
    group = "".join(out)
    return [f'<g transform="translate({W / 2} {H / 2}) rotate({deg:.2f})">{group}</g>']


def _kr():
    red, blue = "#CD2E3A", "#0047A0"
    r = H / 4
    red_half = f"M{-r} 0A{r} {r} 0 0 1 {r} 0A{r / 2} {r / 2} 0 0 0 0 0A{r / 2} {r / 2} 0 0 1 {-r} 0Z"
    taegeuk = disc(blue, 0, 0, r) + path(red, red_half)
    out = [*field(WH), f'<g transform="translate({W / 2} {H / 2}) rotate({DIAG:.2f})">{"".join(taegeuk)}</g>']
    for kind, deg in (("111", -90 + DIAG), ("010", 90 - DIAG), ("101", -90 - DIAG), ("000", 90 + DIAG)):
        out += _trigram(kind, deg)
    return out


def _ky():
    badge = e.shield(WH, FLY_X, FLY_Y + 1, 9.4) + box("#CE1126", FLY_X - 3.76, FLY_Y - 3.7, 7.52, 2.4)
    badge += box("#3A75C4", FLY_X - 3.6, FLY_Y + 1.4, 7.2, 1.0) + box("#3A75C4", FLY_X - 3.2, FLY_Y + 3, 6.4, 1.0)
    return blue_ensign(badge + [s for dx in (-1.8, 0, 1.8) for s in star("#009E49", FLY_X + dx, FLY_Y - 0.4, 0.9)])


def _kz():
    sky, gold = "#00AFCA", "#FEC50C"
    out = field(sky) + sun(gold, W / 2 + 1, H * 0.42, 3.2, 32, 5.6) + e.eagle(gold, W / 2 + 1, H * 0.74, 5.6)
    for i in range(6):
        out += poly(gold, (2.2, 1.6 + i * 3.8), (3.4, 3.4 + i * 3.8), (2.2, 5.2 + i * 3.8), (1.0, 3.4 + i * 3.8))
    return out


def _lc():
    sky, gold = "#65CFFF", "#FCD116"
    cx = W / 2
    out = field(sky) + poly(WH, (cx, 3.2), (cx + 6, H - 2.6), (cx - 6, H - 2.6))
    out += poly(BK, (cx, 5.6), (cx + 4.8, H - 2.6), (cx - 4.8, H - 2.6))
    return out + poly(gold, (cx, H / 2 + 0.4), (cx + 6, H - 2.6), (cx - 6, H - 2.6))


def _lk():
    gold, maroon = "#FFBE29", "#8D153A"
    b = 1.2
    out = field(gold) + box("#00534E", b, b, 3.4, H - 2 * b) + box("#E57200", b + 3.4, b, 3.4, H - 2 * b)
    out += box(maroon, 9.2, b, W - 9.2 - b, H - 2 * b) + e.beast(gold, 19.8, H / 2, 10)
    for x, y in ((11.2, 3.2), (W - 3.2, 3.2), (11.2, H - 3.2), (W - 3.2, H - 3.2)):
        out += disc(gold, x, y, 0.9)
    return out


def _lr():
    red, blue = "#BF0A30", "#002868"
    out = hs(*([red, WH] * 5 + [red]))
    s = H * 5 / 11
    return out + box(blue, 0, 0, s * 1.1, s) + star(WH, s * 0.55, s / 2, 2.6)


def _ls():
    blue, green = "#00209F", "#009543"
    out = hs(blue, WH, green, w=(3, 4, 3)) + poly(BK, (W / 2, 7.4), (W / 2 + 4.4, 14.6), (W / 2 - 4.4, 14.6))
    return out + box(BK, W / 2 - 5, 14.2, 10, 1.2) + disc(BK, W / 2, 7.4, 0.8)


def _ly():
    out = hs("#E70013", BK, "#239E46", w=(1, 2, 1)) + crescent(WH, W / 2 - 0.6, H / 2, 2.8, 0.7, 2.3)
    return out + star(WH, W / 2 + 1.6, H / 2, 1.3)


def _ma():
    red, green = "#C1272D", "#006233"
    pts = " ".join(
        f"{W / 2 + 4.8 * math.cos(math.radians(-90 + i * 144)):.2f},{H / 2 + 0.4 + 4.8 * math.sin(math.radians(-90 + i * 144)):.2f}"
        for i in range(5)
    )
    return [
        *field(red),
        f'<polygon fill="none" stroke="{green}" stroke-width="0.9" stroke-linejoin="miter" points="{pts}"/>',
    ]


def _md():
    out = vs("#003DA5", "#FFD200", "#CC092F") + e.eagle("#B07E1E", W / 2, H / 2 - 0.4, 9)
    return out + e.shield("#CC092F", W / 2, H / 2 + 0.6, 3.4) + box("#003DA5", W / 2 - 1.36, H / 2 + 0.6, 2.72, 1.2)


def _mh():
    blue, orange = "#003893", "#DD7500"
    out = field(blue) + poly(orange, (0, H), (W, 1.2), (W, 4.8)) + poly(WH, (0, H), (W, 0), (W, 1.2))
    return out + star(WH, 6.4, 6.4, 4.4, 24, inner=0.5) + star(WH, 6.4, 6.4, 5.4, 4, inner=0.18)


def _mk():
    red, yel = "#D20000", "#FFE600"
    cx, cy = W / 2, H / 2
    out = field(red)
    for ang in (0, 45, 90, 135, 180, 225, 270, 315):
        a = math.radians(ang)
        ex, ey = cx + 30 * math.cos(a), cy + 30 * math.sin(a)
        px, py = -math.sin(a), math.cos(a)
        out += poly(yel, (cx, cy), (ex + px * 3.4, ey + py * 3.4), (ex - px * 3.4, ey - py * 3.4))
    return out + disc(red, cx, cy, 4.2) + disc(yel, cx, cy, 3.4)


def _mn():
    red, blue, gold = "#C4272F", "#015197", "#F9CF02"
    x, _cy = W / 6, H / 2
    out = vs(red, blue, red)
    out += poly(gold, (x, 3.4), (x + 0.8, 4.6), (x, 5.6), (x - 0.8, 4.6)) + disc(gold, x, 7.2, 1.1)
    out += crescent(gold, x, 8.4, 1.4, 0, 1.2, dy=-0.6)
    out += poly(gold, (x - 1.6, 10.6), (x + 1.6, 10.6), (x, 11.6)) + box(gold, x - 1.6, 12, 3.2, 0.6)
    out += (
        disc(gold, x, 14.6, 1.5)
        + box(gold, x - 1.6, 16.8, 3.2, 0.6)
        + poly(gold, (x - 1.6, 18.4), (x + 1.6, 18.4), (x, 17.4))
    )
    return out + box(gold, x - 2.8, 10.6, 0.8, 8.4) + box(gold, x + 2.0, 10.6, 0.8, 8.4)


def _mo():
    green, gold = "#00785E", "#FBD116"
    cx, cy = W / 2, H / 2 + 1.6
    out = field(green) + star(gold, cx, 5.6, 1.6)
    for dx, dy in ((-3.6, 6.8), (3.6, 6.8), (-6, 9.2), (6, 9.2)):
        out += star(gold, cx + dx, dy, 1.0)
    out += path(
        WH,
        f"M{cx} {cy + 1.6}C{cx - 1.4} {cy} {cx - 1.2} {cy - 2.2} {cx} {cy - 3.4}C{cx + 1.2} {cy - 2.2} {cx + 1.4} {cy} {cx} {cy + 1.6}Z",
    )
    out += path(
        WH,
        f"M{cx - 0.4} {cy + 1.6}C{cx - 3.4} {cy + 1.2} {cx - 4.2} {cy - 0.8} {cx - 4.2} {cy - 2}C{cx - 2.2} {cy - 1.4} {cx - 1} {cy} {cx - 0.4} {cy + 1.6}Z",
    )
    out += path(
        WH,
        f"M{cx + 0.4} {cy + 1.6}C{cx + 3.4} {cy + 1.2} {cx + 4.2} {cy - 0.8} {cx + 4.2} {cy - 2}C{cx + 2.2} {cy - 1.4} {cx + 1} {cy} {cx + 0.4} {cy + 1.6}Z",
    )
    out += box(WH, cx - 4.6, cy + 2.2, 9.2, 0.7)
    return out + box(WH, cx - 3.6, cy + 3.4, 7.2, 0.6) + box(WH, cx - 2.6, cy + 4.4, 5.2, 0.6)


def _mp():
    blue = "#0071BC"
    cx, cy = W / 2, H / 2
    out = field(blue) + e.wreath("#7AC36A", cx, cy, 7.4, 1.6) + ring("#F2C200", cx, cy, 6.0, 0.4)
    out += poly(
        "#9E9E9E",
        (cx - 1.4, cy + 6.4),
        (cx + 1.4, cy + 6.4),
        (cx + 1.0, cy),
        (cx + 2.2, cy - 1.6),
        (cx - 2.2, cy - 1.6),
        (cx - 1.0, cy),
    )
    return out + star(WH, cx, cy - 0.8, 3.6)


def _mr():
    red, green, gold = "#D01C1F", "#00A95C", "#FFD700"
    out = hs(red, green, red, w=(3, 14, 3)) + crescent(gold, W / 2, H / 2 - 1.4, 4.8, 0, 4.4, dy=-1.6)
    return out + star(gold, W / 2, H / 2 - 3.4, 1.7)


def _ms():
    badge = e.shield("#00A2DD", FLY_X, FLY_Y + 0.6, 9.4) + box("#2E8540", FLY_X - 3.76, FLY_Y + 1.6, 7.52, 1.6)
    badge += box("#8B4513", FLY_X + 1.1, FLY_Y - 3.4, 0.6, 5.6) + box("#8B4513", FLY_X - 0.2, FLY_Y - 2.2, 3.2, 0.6)
    return blue_ensign(badge + box("#2E8540", FLY_X - 1.6, FLY_Y - 2.6, 1.6, 4.4))


def _mt():
    red, grey = "#CF142B", "#A9A9A9"
    cx, cy = 5.0, 5.0
    out = vs(WH, red) + box(red, cx - 1.1, cy - 3.6, 2.2, 7.2) + box(red, cx - 3.6, cy - 1.1, 7.2, 2.2)
    return out + box(grey, cx - 0.8, cy - 3.3, 1.6, 6.6) + box(grey, cx - 3.3, cy - 0.8, 6.6, 1.6)


def _mv():
    red, green = "#D21034", "#007E3A"
    out = field(red) + box(green, 6, 6, W - 12, H - 12)
    return out + crescent(WH, W / 2 + 0.8, H / 2, 4.0, 1.4, 3.5)


def _mw():
    red = "#CE1126"
    out = hs(BK, red, "#339E35")
    half = sun(red, W / 2, 7.2, 3.4, 31, 6.2, rot=-90)
    return [
        *out,
        f'<clipPath id="mw-sun"><rect width="{W}" height="7.2"/></clipPath>',
        f'<g clip-path="url(#mw-sun)">{"".join(half)}</g>',
    ]


def _mx():
    green, red, brown = "#006847", "#CE1126", "#8C5A2B"
    cx, cy = W / 2, H / 2
    out = vs(green, WH, red) + e.wreath(green, cx, cy + 0.4, 3.8, 0.8)
    out += poly("#3B8A3B", (cx - 1.8, cy + 2.4), (cx + 1.8, cy + 2.4), (cx + 1.2, cy + 0.6), (cx - 1.2, cy + 0.6))
    return out + e.eagle(brown, cx, cy - 0.8, 6.0)


def _my():
    blue, yel = "#010066", "#FFCC00"
    out = hs(*(["#CC0001", WH] * 7))
    cw, ch = W / 2, H * 8 / 14
    out += box(blue, 0, 0, cw, ch) + crescent(yel, cw * 0.36, ch / 2, 4.6, 1.4, 3.9)
    return out + star(yel, cw * 0.64, ch / 2, 3.3, 14, inner=0.5)


def _mz():
    green, yel, red = "#009739", "#FCE100", "#D21034"
    out = hs(green, WH, BK, WH, yel, w=(6, 1, 6, 1, 6)) + hoist_triangle(red, W * 0.43)
    out += star(yel, W * 0.15, H / 2, 4.4) + box(WH, W * 0.15 - 1.6, H / 2 - 0.6, 3.2, 2)
    return (
        out
        + band(BK, W * 0.15 - 2.2, H / 2 - 2.4, W * 0.15 + 2.2, H / 2 + 2.4, 0.6)
        + band(BK, W * 0.15 + 2.2, H / 2 - 2.4, W * 0.15 - 2.2, H / 2 + 2.4, 0.6)
    )


FLAGS = {
    "je": _je,
    "jm": _jm,
    "jo": _jo,
    "jp": lambda: field(WH) + disc("#BC002D", W / 2, H / 2, H * 0.3),
    "ke": _ke,
    "kg": _kg,
    "kh": _kh,
    "ki": _ki,
    "km": _km,
    "kn": _kn,
    "kp": _kp,
    "kr": _kr,
    "kw": lambda: hs("#007A3D", WH, "#CE1126") + poly(BK, (0, 0), (W / 4, H / 3), (W / 4, 2 * H / 3), (0, H)),
    "ky": _ky,
    "kz": _kz,
    "la": lambda: hs("#CE1126", "#002868", "#CE1126", w=(1, 2, 1)) + disc(WH, W / 2, H / 2, 4.8),
    "lb": lambda: hs("#ED1C24", WH, "#ED1C24", w=(1, 2, 1)) + e.tree("#00A651", W / 2, H / 2, 10),
    "lc": _lc,
    "li": lambda: hs("#002B7F", "#CE1126") + e.crown("#FFD83D", W * 0.22, H * 0.24, 4.6),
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
    "me": lambda: (
        field("#D3AE3B") + box("#C40308", 1.2, 1.2, W - 2.4, H - 2.4) + e.eagle("#D3AE3B", W / 2, H / 2, 13, heads=2)
    ),
    "mg": lambda: hs("#FC3D32", "#007E3A") + box(WH, 0, 0, W / 3, H),
    "mh": _mh,
    "mk": _mk,
    "ml": lambda: vs("#14B53A", "#FCD116", "#CE1126"),
    "mm": lambda: hs("#FECB00", "#34B233", "#EA2839") + star(WH, W / 2, H / 2 + 0.8, 8.4),
    "mn": _mn,
    "mo": _mo,
    "mp": _mp,
    "mr": _mr,
    "ms": _ms,
    "mt": _mt,
    "mu": lambda: hs("#EA2839", "#1A206D", "#FFD500", "#00A551"),
    "mv": _mv,
    "mw": _mw,
    "mx": _mx,
    "my": _my,
    "mz": _mz,
}

_TURN = turn
