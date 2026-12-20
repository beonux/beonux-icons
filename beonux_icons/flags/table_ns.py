"""Flags N to S, each from its construction sheet (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import FLY_X, FLY_Y, blue_ensign, canton, union
from .draw import H, W, band, box, crescent, disc, field, hoist_triangle, hs, poly, ring, star, sun, vs

WH, BK = "#FFFFFF", "#000000"


def _nordic(ground: str, x: float, *crosses: tuple[str, float]) -> list[str]:
    out = field(ground)
    for c, t in crosses:
        out += box(c, W * x - t / 2, 0, t, H) + box(c, 0, H / 2 - t / 2, W, t)
    return out


def _na():
    blue, red, green, gold = "#003580", "#D21034", "#009543", "#FFCE00"
    out = poly(blue, (0, 0), (W, 0), (0, H)) + poly(green, (W, 0), (W, H), (0, H))
    out += band(WH, 0, H, W, 0, 8.4) + band(red, 0, H, W, 0, 6.2)
    return out + sun(gold, 6.6, 6.0, 2.0, 12, 3.8) + ring(blue, 6.6, 6.0, 1.6, 0.4)


def _ni():
    blue = "#0067C6"
    cx, cy = W / 2, H / 2
    out = hs(blue, WH, blue) + poly("#F2C200", (cx, cy - 3.2), (cx + 3.4, cy + 2.6), (cx - 3.4, cy + 2.6))
    out += poly("#4FA3E0", (cx, cy - 2.2), (cx + 2.4, cy + 1.9), (cx - 2.4, cy + 1.9))
    return out + poly(
        "#3A8E3A", (cx - 2.4, cy + 1.9), (cx - 1, cy + 0.4), (cx, cy + 1.4), (cx + 1.2, cy + 0.2), (cx + 2.4, cy + 1.9)
    )


def _np():
    crimson, blue = "#DC143C", "#003893"
    x0, w = 6.0, 19.6
    shape = [(x0, 0.6), (x0 + 0.96 * w, H * 0.5), (x0 + 0.34 * w, H * 0.5), (x0 + w, H - 0.6), (x0, H - 0.6)]
    pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in shape)
    out = [f'<polygon fill="{crimson}" stroke="{blue}" stroke-width="1.3" stroke-linejoin="miter" points="{pts}"/>']
    out += crescent(WH, x0 + 4.6, 6.8, 2.4, 0, 2.2, dy=-1.3) + sun(WH, x0 + 4.6, 7.6, 1.0, 8, 1.9)
    return out + sun(WH, x0 + 4.8, 17.2, 2.0, 12, 3.4)


def _nu():
    yel = "#FEDD00"
    out = field(yel) + canton(union()) + disc("#012169", W / 4, H / 4, 2.0) + star(yel, W / 4, H / 4, 1.7)
    for dx, dy in ((0, -4.2), (0, 4.2), (-5.4, 0), (5.4, 0)):
        out += star(yel, W / 4 + dx, H / 4 + dy, 0.9)
    return out


def _nz():
    out: list[str] = []
    f = 1.0
    for x, y, r in ((0, -7.6, 1.9), (0, 7.4, 2.1), (-4.0, -1.0, 1.8), (4.2, -2.6, 1.6)):
        out += star(WH, FLY_X + x * f, FLY_Y + y * f, r + 0.55) + star("#C8102E", FLY_X + x * f, FLY_Y + y * f, r)
    return blue_ensign(out)


def _om():
    red, green = "#DB161B", "#008000"
    out = hs(WH, red, green) + box(red, 0, 0, W * 0.27, H)
    return out + band(WH, 1.6, 1.4, 7.0, 6.6, 0.6) + band(WH, 7.0, 1.4, 1.6, 6.6, 0.6) + box(WH, 3.9, 1.6, 0.8, 5.4)


def _pa():
    blue, red = "#005293", "#D21034"
    out = field(WH) + box(red, W / 2, 0, W / 2, H / 2) + box(blue, 0, H / 2, W / 2, H / 2)
    return out + star(blue, W / 4, H / 4, 2.6) + star(red, 3 * W / 4, 3 * H / 4, 2.6)


def _pf():
    red, gold, blue = "#CE1126", "#FFCE00", "#083D9C"
    cx, cy = W / 2, H / 2
    out = [
        *hs(red, WH, red, w=(1, 2, 1)),
        f'<clipPath id="pf-sun"><rect x="0" y="0" width="{W}" height="{cy + 0.6}"/></clipPath>',
    ]
    out += [f'<g clip-path="url(#pf-sun)">{disc(gold, cx, cy + 0.6, 4.2)[0]}</g>']
    for i in range(3):
        out += box(blue, cx - 4 + i * 0.6, cy + 1.2 + i * 1.2, 8 - i * 1.2, 0.7)
    return out + poly(red, (cx - 3.4, cy - 0.4), (cx + 3.4, cy - 0.4), (cx + 2.6, cy + 0.6), (cx - 2.6, cy + 0.6))


def _pg():
    red, gold = "#CE1126", "#FCD116"
    out = poly(red, (0, 0), (W, 0), (W, H)) + poly(BK, (0, 0), (W, H), (0, H))
    out += e.southern_cross(WH, W * 0.25, H * 0.66, H * 0.8, k=5)
    tail = (
        f"M{W * 0.55} {H * 0.3}Q{W * 0.7} {H * 0.1} {W * 0.88} {H * 0.22}Q{W * 0.74} {H * 0.24} {W * 0.66} {H * 0.36}"
    )
    return [*out, f'<path fill="{gold}" d="{tail}Z"/>', *band(gold, W * 0.66, H * 0.36, W * 0.8, H * 0.46, 0.8)]


def _ph():
    blue, red, gold = "#0038A8", "#CE1126", "#FCD116"
    out = hs(blue, red) + hoist_triangle(WH, W * 0.433)
    out += sun(gold, W * 0.15, H / 2, 2.0, 8, 4.2, rot=22.5)
    for x, y in ((1.8, 2.6), (1.8, H - 2.6), (W * 0.38, H / 2)):
        out += star(gold, x, y, 1.1)
    return out


def _pk():
    green = "#01411C"
    out = field(green) + box(WH, 0, 0, W / 4, H) + crescent(WH, W * 0.62, H / 2, 6.4, 1.8, 5.6, dy=-1.6)
    return out + star(WH, W * 0.7, H * 0.36, 2.0, rot=-30)


def _pn():
    badge = e.shield("#3E8E3A", FLY_X, FLY_Y + 0.6, 9.4) + poly(
        "#00A2DD", (FLY_X - 3.76, FLY_Y - 3.6), (FLY_X + 3.76, FLY_Y - 3.6), (FLY_X, FLY_Y + 3)
    )
    return blue_ensign(
        badge + box("#F2C200", FLY_X - 0.4, FLY_Y - 2.4, 0.8, 4.4) + box("#F2C200", FLY_X - 1.6, FLY_Y - 1.4, 3.2, 0.7)
    )


def _pt():
    green, red, gold = "#006600", "#FF0000", "#FFCC00"
    cx, cy = W * 0.4, H / 2
    out = vs(green, red, w=(2, 3)) + ring(gold, cx, cy, 4.4, 1.0)
    out += e.shield(red, cx, cy + 0.2, 5.6, 4.6) + e.shield(WH, cx, cy + 0.2, 4.0, 3.2)
    for dx, dy in ((0, -1.2), (-0.9, 0), (0.9, 0), (0, 1.2), (0, 0)):
        out += box("#003399", cx + dx - 0.35, cy + dy - 0.35, 0.7, 0.7)
    return out


def _py():
    red, blue = "#D52B1E", "#0038A8"
    out = hs(red, WH, blue) + ring(BK, W / 2, H / 2, 3.1, 0.3) + e.wreath("#3A8E3A", W / 2, H / 2, 2.4, 0.6)
    return out + star("#F2C200", W / 2, H / 2, 1.3)


def _qa():
    maroon = "#8A1538"
    pts = [(0, 0), (W * 0.32, 0)]
    for i in range(9):
        y0 = H * i / 9
        pts += [(W * 0.44, y0 + H / 18), (W * 0.32, y0 + H / 9)]
    return field(maroon) + poly(WH, *pts, (0, H))


def _rs():
    red, blue = "#C6363C", "#0C4076"
    cx, cy = W * 0.36, H / 2
    out = hs(red, blue, WH) + e.shield(red, cx, cy + 0.4, 9.4, 7.0) + e.eagle(WH, cx, cy + 0.4, 7.4, heads=2)
    return out + e.crown("#EDB92E", cx, cy - 5.6, 2.4)


def _rw():
    blue, yel, green = "#00A1DE", "#FAD201", "#20603D"
    out = hs(blue, yel, green, w=(2, 1, 1)) + sun(yel, W * 0.84, H * 0.22, 1.6, 24, 3.4)
    return out + ring(blue, W * 0.84, H * 0.22, 1.25, 0.35)


def _sa():
    green = "#005430"
    out = (
        field(green)
        + e.script(WH, W / 2, 11.0, 18, 1.0)
        + box(WH, 7, 16.4, 18.4, 0.9)
        + poly(WH, (25.4, 16.4), (27.2, 16.85), (25.4, 17.3))
    )
    return out + box(WH, 6.4, 15.8, 0.8, 2.1) + box(WH, 5.0, 16.4, 1.4, 0.9)


def _sb():
    blue, green, yel = "#0051BA", "#215B33", "#FCD116"
    out = poly(blue, (0, 0), (W, 0), (0, H)) + poly(green, (W, 0), (W, H), (0, H)) + band(yel, 0, H, W, 0, 1.8)
    for x, y in ((3.4, 3), (10.2, 3), (6.8, 6), (3.4, 9), (10.2, 9)):
        out += star(WH, x, y, 1.3)
    return out


def _sc():
    cols = ("#003F87", "#FCD856", "#D62828", WH, "#007A3D")
    edges = [(0, H), (0, 0), (W / 3, 0), (2 * W / 3, 0), (W, 0), (W, H / 3), (W, H)]
    out: list[str] = []
    for i, c in enumerate(cols):
        out += poly(c, (0, H), edges[i + 1], edges[i + 2])
    return out


def _sg():
    red = "#EF3340"
    out = hs(red, WH) + crescent(WH, 6.2, 6.0, 3.8, 1.4, 3.4)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        out += star(WH, 9.0 + 2.1 * math.cos(a), 6.2 + 2.1 * math.sin(a), 0.75)
    return out


def _sh():
    badge = e.shield("#6ABCEB", FLY_X, FLY_Y + 0.6, 9.4) + box("#F2C200", FLY_X - 3.76, FLY_Y - 4.1, 7.52, 3.0)
    badge += box("#3A8E3A", FLY_X - 3, FLY_Y + 1.6, 6, 1.8) + disc(BK, FLY_X, FLY_Y - 2.6, 0.7)
    return blue_ensign(badge)


def _si():
    blue, red = "#0000FF", "#FF0000"
    cx, cy = W * 0.29, H * 0.32
    out = hs(WH, blue, red) + e.shield(red, cx, cy, 7.4, 5.6) + e.shield(blue, cx, cy, 6.0, 4.4)
    out += poly(WH, (cx - 2, cy + 1.2), (cx - 0.8, cy - 0.8), (cx, cy - 2.2), (cx + 0.8, cy - 0.8), (cx + 2, cy + 1.2))
    return out + [s for dx in (-1, 0, 1) for s in star("#FFDD00", cx + dx, cy - 2.4 + abs(dx) * 0.6, 0.5, 6)]


def _sk():
    red, blue = "#EE1C25", "#0B4EA2"
    cx, cy = W * 0.33, H / 2
    out = hs(WH, blue, red) + e.shield(WH, cx, cy, 10, 7.6) + e.shield(red, cx, cy, 8.8, 6.6)
    out += (
        box(WH, cx - 0.5, cy - 3.4, 1, 6.2) + box(WH, cx - 2.2, cy - 2.2, 4.4, 1) + box(WH, cx - 1.6, cy - 0.4, 3.2, 1)
    )
    return out + [d for dx in (-1.8, 0, 1.8) for d in disc(blue, cx + dx, cy + 3.2 - abs(dx) * 0.4, 1.4)]


def _sm():
    out = hs(WH, "#5EB6E4") + e.wreath("#3A8E3A", W / 2, H / 2, 4.8, 0.8) + e.shield("#5EB6E4", W / 2, H / 2, 6.4)
    for dx in (-1.4, 0, 1.4):
        out += box(WH, W / 2 + dx - 0.5, H / 2 - 1.4, 1, 2.4)
    return out + e.crown("#F2C200", W / 2, H / 2 - 4.6, 2.6)


def _ss():
    out = hs(BK, WH, "#DA121A", WH, "#078930", w=(6, 1, 6, 1, 6)) + hoist_triangle("#0F47AF", W * 0.4)
    return out + star("#FCDD09", W * 0.12, H / 2, 2.8, rot=18)


def _sx():
    out = hs("#DC171D", "#012A87") + hoist_triangle(WH, W * 0.47)
    out += e.shield("#F7A80A", W * 0.16, H / 2, 5.4, 4.2) + e.shield("#6ABCEB", W * 0.16, H / 2, 4.2, 3.2)
    return out + star("#F2C200", W * 0.16, H / 2 - 3.6, 1)


def _sz():
    blue, yel, red = "#3E5EB9", "#FFD900", "#B10C0C"
    out = hs(blue, yel, red, yel, blue, w=(3, 1, 8, 1, 3)) + box("#F2C200", 4.6, H / 2 - 0.3, 22.8, 0.6)
    shield = f"M{W / 2 - 7} {H / 2}Q{W / 2} {H / 2 - 5} {W / 2 + 7} {H / 2}Q{W / 2} {H / 2 + 5} {W / 2 - 7} {H / 2}Z"
    out += [f'<path fill="{WH}" d="{shield}"/>']
    out += [f'<clipPath id="sz-half"><rect x="{W / 2}" y="0" width="{W / 2}" height="{H}"/></clipPath>']
    return [*out, f'<g clip-path="url(#sz-half)"><path fill="{BK}" d="{shield}"/></g>']


FLAGS = {
    "na": _na,
    "ne": lambda: hs("#E05206", WH, "#0DB02B") + disc("#E05206", W / 2, H / 2, 3.4),
    "nf": lambda: vs("#007A3D", WH, "#007A3D", w=(7, 9, 7)) + e.tree("#007A3D", W / 2, H / 2, 13),
    "ng": lambda: vs("#008751", WH, "#008751"),
    "ni": _ni,
    "nl": lambda: hs("#AE1C28", WH, "#21468B"),
    "no": lambda: _nordic("#BA0C2F", 8 / 22, (WH, H * 4 / 16), ("#00205B", H * 2 / 16)),
    "np": _np,
    "nr": lambda: (
        field("#002B7F") + box("#FFC61E", 0, H * 11 / 24, W, H / 12) + star(WH, W * 0.25, H * 0.73, 2.8, 12, inner=0.5)
    ),
    "nu": _nu,
    "nz": _nz,
    "om": _om,
    "pa": _pa,
    "pe": lambda: vs("#D91023", WH, "#D91023"),
    "pf": _pf,
    "pg": _pg,
    "ph": _ph,
    "pk": _pk,
    "pl": lambda: hs(WH, "#DC143C"),
    "pn": _pn,
    "pr": lambda: (
        hs(*(["#ED0000", WH] * 2 + ["#ED0000"]))
        + hoist_triangle("#0050F0", W * 0.433)
        + star(WH, W * 0.144, H / 2, 3.2)
    ),
    "ps": lambda: hs(BK, WH, "#007A3D") + hoist_triangle("#CE1126", W / 3),
    "pt": _pt,
    "pw": lambda: field("#4AADD6") + disc("#FFDE00", W * 0.45, H / 2, H * 0.3),
    "py": _py,
    "qa": _qa,
    "ro": lambda: vs("#002B7F", "#FCD116", "#CE1126"),
    "rs": _rs,
    "ru": lambda: hs(WH, "#0039A6", "#D52B1E"),
    "rw": _rw,
    "sa": _sa,
    "sb": _sb,
    "sc": _sc,
    "sd": lambda: hs("#D21034", WH, BK) + hoist_triangle("#007229", W / 3),
    "se": lambda: _nordic("#006AA7", 6 / 16, ("#FECC00", H * 2 / 10)),
    "sg": _sg,
    "sh": _sh,
    "si": _si,
    "sk": _sk,
    "sl": lambda: hs("#1EB53A", WH, "#0072C6"),
    "sm": _sm,
    "sn": lambda: vs("#00853F", "#FDEF42", "#E31B23") + star("#00853F", W / 2, H / 2, 4.0),
    "so": lambda: field("#4189DD") + star(WH, W / 2, H / 2, 5.4),
    "sr": lambda: hs("#377E3F", WH, "#B40A2D", WH, "#377E3F", w=(2, 1, 4, 1, 2)) + star("#ECC81D", W / 2, H / 2, 4.6),
    "ss": _ss,
    "st": lambda: (
        hs("#12AD2B", "#FFCE00", "#12AD2B", w=(2, 3, 2))
        + hoist_triangle("#D21034", W * 0.25)
        + star(BK, W * 0.48, H / 2, 2.6)
        + star(BK, W * 0.72, H / 2, 2.6)
    ),
    "sv": lambda: (
        hs("#0047AB", WH, "#0047AB")
        + e.wreath("#3A8E3A", W / 2, H / 2, 3.6, 0.8)
        + poly("#F2C200", (W / 2, H / 2 - 2.4), (W / 2 + 2.6, H / 2 + 1.8), (W / 2 - 2.6, H / 2 + 1.8))
    ),
    "sx": _sx,
    "sy": lambda: (
        hs("#007A3D", WH, BK) + [s for x in (W * 0.3, W / 2, W * 0.7) for s in star("#CE1126", x, H / 2, 2.4)]
    ),
    "sz": _sz,
}
