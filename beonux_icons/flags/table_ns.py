"""Flags N to S, each from its construction sheet, composed in the circle (docs/FLAGS.md)."""

from __future__ import annotations

import math

from . import emblems as e
from .common import blue_ensign, canton, union
from .draw import H, W, band, box, crescent, disc, field, hoist_triangle, hs, path, poly, ring, star, sun, vs
from .golden import SECTION, C, place, position

WH, BK = "#FFFFFF", "#000000"
U = 20  # an emblem's box: drawn centred on (0, 0), 20 units across (golden.place)


def _nordic(ground: str, *crosses: tuple[str, float]) -> list[str]:
    """A Nordic cross: its upright on the golden section of the diameter, bands outer to inner."""
    out = field(ground)
    for c, t in crosses:
        out += box(c, SECTION - t / 2, 0, t, H) + box(c, 0, C - t / 2, W, t)
    return out


def _na():
    blue, red, green, gold = "#003580", "#D21034", "#009543", "#FFCE00"
    out = poly(blue, (0, 0), (W, 0), (0, H)) + poly(green, (W, 0), (W, H), (0, H))
    out += band(WH, 0, H, W, 0, 7.6) + band(red, 0, H, W, 0, 5.4)
    return out + place(sun(gold, 0, 0, 5.4, 12, 10) + ring(blue, 0, 0, 4.4, 1.2), -3, -2, 3)


def _ni():
    blue = "#0067C6"
    emblem = poly("#F2C200", (0, -10), (10.4, 8), (-10.4, 8)) + poly("#4FA3E0", (0, -6.4), (7.2, 5.6), (-7.2, 5.6))
    emblem += poly("#3A8E3A", (-7.2, 5.6), (-3.2, 1.0), (0, 3.6), (3.4, 0.4), (7.2, 5.6))
    return hs(blue, WH, blue) + place(emblem, 0, 0, 3)


def _nf():
    green = "#007A3D"
    pine = box(green, -0.8, 6, 1.6, 4)
    for top, base, half in ((-10, -5, 2.4), (-7, -1.6, 3.8), (-4, 1.8, 5.0), (-0.8, 5, 6.0), (2.4, 7.4, 6.4)):
        pine += poly(green, (0, top), (half, base), (-half, base))
    return vs(green, WH, green, w=(7, 9, 7)) + place(pine, 0, 0, 1)


def _np():
    """The double pennant on a white ground inside the circle, its blue border kept."""
    crimson, blue = "#DC143C", "#003893"
    x0, top, foot, w = 6.0, 2.8, 19.2, 11.0
    shape = [(x0, top), (x0 + 0.96 * w, C), (x0 + 0.34 * w, C), (x0 + w, foot), (x0, foot)]
    pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in shape)
    out = [
        *field(WH),
        f'<polygon fill="{crimson}" stroke="{blue}" stroke-width="1.2" stroke-linejoin="miter" points="{pts}"/>',
    ]
    moon = crescent(WH, 0, 0, 8.4, 0, 7.4, dy=-4.6) + sun(WH, 0, 2.4, 3.4, 8, 6.4)
    return out + place(moon, -1, -2, 3) + place(sun(WH, 0, 0, 5.8, 12, 10), -1, 2, 3)


def _nu():
    yel, blue = "#FEDD00", "#012169"
    cx = cy = W / 4
    out = field(yel) + canton(union()) + disc(blue, cx, cy, 1.9) + star(yel, cx, cy, 1.6)
    for dx, dy in ((0, -3.6), (0, 3.6), (-3.6, 0), (3.6, 0)):
        out += star(yel, cx + dx, cy + dy, 0.9)
    return out


def _nz():
    cross: list[str] = []
    for x, y, rr in ((0, -7.8, 1.9), (0, 7.6, 2.1), (-4.4, -1.0, 1.8), (4.6, -2.8, 1.6)):
        cross += star(WH, x, y, rr + 0.7) + star("#C8102E", x, y, rr)
    return blue_ensign(place(cross, 2, 0, 1))


def _om():
    red, green = "#DB161B", "#008000"
    out = hs(WH, red, green) + box(red, 0, 0, position(-2), H)
    emblem = band(WH, -7, -7, 7, 7, 2.2) + band(WH, 7, -7, -7, 7, 2.2) + box(WH, -1.6, -8, 3.2, 12)
    emblem += path(WH, "M-4.4 2.4H4.4L0 9.6Z")
    return out + place(emblem, -3, -2, 3)


def _pa():
    blue, red = "#005293", "#D21034"
    out = field(WH) + box(red, C, 0, C, C) + box(blue, 0, C, C, C)
    return out + place(star(blue, 0, 0, 10), -2, -2, 3) + place(star(red, 0, 0, 10), 2, 2, 3)


def _pf():
    red, gold, blue = "#CE1126", "#FFCE00", "#083D9C"
    emblem = path(gold, "M-7.6 1.4A7.6 7.6 0 0 1 7.6 1.4Z")
    emblem += poly(red, (-8.4, -0.6), (8.4, -0.6), (6.4, 1.6), (-6.4, 1.6))
    for i in range(3):
        emblem += box(blue, -8 + i * 1.6, 3.0 + i * 2.4, 16 - i * 3.2, 1.6)
    return hs(red, WH, red, w=(1, 2, 1)) + place(emblem, 0, 0, 2)


def _pg():
    red, gold = "#CE1126", "#FCD116"
    out = poly(red, (0, 0), (W, 0), (W, H)) + poly(BK, (0, 0), (W, H), (0, H))
    out += place(e.southern_cross(WH, 0, 0, 24, k=5), -2, 2, 2)
    bird = path(
        gold,
        "M6 -8.4C8.6 -8.6 9.8 -6.4 8.4 -4.6C6.4 -2 2.4 0.6 -1.4 2.8C-4.8 4.8 -7.4 7.4 -9.6 9.6C-8.4 5.4 -5.6 1.4 -1.6 -1.6C1.4 -4 3.4 -8.2 6 -8.4Z",
    )
    bird += poly(gold, (8.6, -7.6), (10, -7.0), (8.8, -6.4)) + poly(gold, (4.4, -5.2), (-1.4, -9.4), (2.2, -3.2))
    bird.append(
        f'<path fill="none" stroke="{gold}" stroke-width="1" stroke-linecap="round" d="M0.4 0.6Q-2 7 -6.4 9.6"/>'
    )
    return out + place(bird, 2, -2, 2)


def _ph():
    blue, red, gold = "#0038A8", "#CE1126", "#FCD116"
    out = hs(blue, red) + hoist_triangle(WH, position(2))
    out += place(sun(gold, 0, 0, 4.6, 8, 10, rot=22.5), -1, 0, 3)
    for i, j in ((-3, -2), (-3, 2), (1, 0)):
        out += place(star(gold, 0, 0, 10), i, j, 4)
    return out


def _pk():
    green = "#01411C"
    out = field(green) + box(WH, 0, 0, position(-2), H)
    emblem = crescent(WH, 0, 0.6, 9.2, 2.6, 7.8, dy=-2.4) + star(WH, 4.6, -4.0, 3.0, rot=-30)
    return out + place(emblem, 1, 0, 1)


def _pn():
    badge = e.shield("#3E8E3A", 0, 0, U) + poly("#00A2DD", (-8, -10), (8, -10), (0, 4))
    badge += box("#F2C200", -0.9, -7, 1.8, 10) + box("#F2C200", -3.6, -4.8, 7.2, 1.6)
    return blue_ensign(place(badge, 2, 0, 2))


def _portugal():
    green, red, gold, blue = "#006600", "#FF0000", "#FFCC00", "#003399"
    arms = ring(gold, 0, 0, 7.6, 2.0) + band(gold, -8, 2.6, 8, -2.6, 1.4)
    arms += e.shield(red, 0, 0.4, 11.6, 9.4) + e.shield(WH, 0, 0.4, 8.2, 6.4)
    for dx, dy in ((0, -2.4), (-1.9, 0), (1.9, 0), (0, 2.4), (0, 0)):
        arms += box(blue, dx - 0.75, dy - 0.75, 1.5, 1.5)
    return vs(green, red, w=(SECTION, W - SECTION)) + place(arms, -1, 0, 1)


def _py():
    red, blue = "#D52B1E", "#0038A8"
    seal = ring(BK, 0, 0, 9.2, 1.2) + e.wreath("#3A8E3A", 0, 0, 6.6, 1.8) + star("#F2C200", 0, 0, 3.8)
    return hs(red, WH, blue) + place(seal, 0, 0, 3)


def _qa():
    base, tip = position(-3), position(-1)
    pts = [(0, -1), (base, -1)]
    for i in range(9):
        y0 = H * i / 9
        pts += [(tip, y0 + H / 18), (base, y0 + H / 9)]
    return field("#8A1538") + poly(WH, *pts, (base, H + 1), (0, H + 1))


def _rs():
    red, blue = "#C6363C", "#0C4076"
    arms = e.shield(red, 0, 1.6, 16.4, 12.4) + e.eagle(WH, 0, 2.2, 12.6, heads=2)
    arms += e.crown("#EDB92E", 0, -8.4, 6.4)
    return hs(red, blue, WH) + place(arms, -1, 0, 1)


def _rw():
    blue, yel, green = "#00A1DE", "#FAD201", "#20603D"
    emblem = sun(yel, 0, 0, 5, 24, 10) + ring(blue, 0, 0, 4.0, 1.2)
    return hs(blue, yel, green, w=(2, 1, 1)) + place(emblem, 2, -2, 3)


def _sa():
    emblem = e.script(WH, 0, -2.4, 17, 1.6) + box(WH, -6.4, 5.4, 14.6, 1.4)
    emblem += poly(WH, (8.2, 5.4), (10, 6.1), (8.2, 6.8)) + box(WH, -7.4, 4.4, 1.2, 3.4) + box(WH, -9.6, 5.4, 2.2, 1.4)
    return field("#005430") + place(emblem, 0, 0, 1)


def _sb():
    blue, green, yel = "#0051BA", "#215B33", "#FCD116"
    out = poly(blue, (0, 0), (W, 0), (0, H)) + poly(green, (W, 0), (W, H), (0, H)) + band(yel, 0, H, W, 0, 1.8)
    stars: list[str] = []
    for x, y in ((-6, -6), (6, -6), (0, 0), (-6, 6), (6, 6)):
        stars += star(WH, x, y, 3.4)
    return out + place(stars, -2, -2, 2)


def _sc():
    """Five bands fanning from the circle's lower hoist point."""
    cols = ("#003F87", "#FCD856", "#D62828", WH, "#007A3D")
    o = (C - C / math.sqrt(2), C + C / math.sqrt(2))
    edges = [(-1, -1), (W / 3, -1), (2 * W / 3, -1), (W + 1, -1), (W + 1, H / 3), (W + 1, H + 1)]
    out = field(cols[0])
    for i, c in enumerate(cols[1:]):
        out += poly(c, o, edges[i + 1], edges[i + 2])
    return out + poly(cols[-1], o, (W + 1, H + 1), (-1, H + 1))


def _sg():
    red = "#EF3340"
    emblem = crescent(WH, -1.6, 0, 8.4, 2.6, 7.4)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        emblem += star(WH, 3.4 + 3.6 * math.cos(a), 0.4 + 3.6 * math.sin(a), 1.5)
    return hs(red, WH) + place(emblem, -1, -2, 2)


def _sh():
    badge = e.shield("#6ABCEB", 0, 0, U) + box("#F2C200", -8, -10, 16, 6.4)
    badge += box("#3A8E3A", -6.4, 2.4, 12.8, 3.6) + disc(BK, 0, -7, 1.6)
    return blue_ensign(place(badge, 2, 0, 2))


def _si():
    blue, red = "#0000FF", "#FF0000"
    arms = e.shield(red, 0, 0, U, 15) + e.shield(blue, 0, 0.2, 16.6, 12)
    arms += poly(WH, (-5.4, 3.2), (-2.2, -2), (0, -5.4), (2.2, -2), (5.4, 3.2))
    arms += box(blue, -5.4, 3.8, 10.8, 1.2)
    arms += [s for dx in (-2.6, 0, 2.6) for s in star("#FFDD00", dx, -6.4 + abs(dx) * 0.4, 1.3, 6)]
    return hs(WH, blue, red) + place(arms, -2, -1, 2)


def _sk():
    red, blue = "#EE1C25", "#0B4EA2"
    arms = e.shield(WH, 0, 0, 17.6, 13.4) + e.shield(red, 0, 0, 15.6, 11.6)
    arms += box(WH, -0.9, -6, 1.8, 10.6) + box(WH, -3.8, -3.8, 7.6, 1.6) + box(WH, -2.8, -0.6, 5.6, 1.6)
    arms += [d for dx in (-3.0, 0, 3.0) for d in disc(blue, dx, 5.6 - abs(dx) * 0.4, 2.4)]
    return hs(WH, blue, red) + place(arms, -1, 0, 1)


def _sm():
    arms = e.wreath("#3A8E3A", 0, 1, 8.6, 1.6) + e.shield("#F2C200", 0, 1.4, 12.6) + e.shield("#5EB6E4", 0, 1.4, 10.4)
    for dx in (-2.6, 0, 2.6):
        arms += box(WH, dx - 0.9, -1.8, 1.8, 4.2)
    arms += e.crown("#F2C200", 0, -7.4, 5.2)
    return hs(WH, "#5EB6E4") + place(arms, 0, 0, 1)


def _ss():
    out = hs(BK, WH, "#DA121A", WH, "#078930", w=(6, 1, 6, 1, 6)) + hoist_triangle("#0F47AF", C)
    return out + place(star("#FCDD09", 0, 0, 10, rot=18), -2, 0, 3)


def _sx():
    out = hs("#DC171D", "#012A87") + hoist_triangle(WH, C)
    arms = e.shield("#F7A80A", 0, 1.4, 17, 13) + e.shield("#6ABCEB", 0, 1.4, 13, 9.6)
    return out + place(arms + star("#F2C200", 0, -8, 2.2), -2, 0, 3)


def _eswatini():
    blue, yel, red = "#3E5EB9", "#FFD900", "#B10C0C"
    out = hs(blue, yel, red, yel, blue, w=(3, 1, 8, 1, 3))
    rx, ry = 7.6, 4.8
    shield = box("#F2C200", -10, -0.5, 20, 1.0)
    shield += path(WH, f"M{-rx} 0A{rx} {ry} 0 0 1 {rx} 0A{rx} {ry} 0 0 1 {-rx} 0Z")
    shield += path(BK, f"M0 {-ry}A{rx} {ry} 0 0 1 0 {ry}Z")
    return out + place(shield, 0, 0, 1)


def _star_pair():
    """Sao Tome and Principe: two black stars in the yellow band, after the triangle."""
    out = hs("#12AD2B", "#FFCE00", "#12AD2B", w=(2, 3, 2)) + hoist_triangle("#D21034", position(-2))
    return out + place(star(BK, 0, 0, 10), 0, 0, 3) + place(star(BK, 0, 0, 10), 3, 0, 3)


def _sv():
    emblem = e.wreath("#3A8E3A", 0, 0.6, 8.6, 1.8) + poly("#F2C200", (0, -6.4), (6.8, 4.8), (-6.8, 4.8))
    return hs("#0047AB", WH, "#0047AB") + place(emblem, 0, 0, 3)


FLAGS = {
    "na": _na,
    "ne": lambda: hs("#E05206", WH, "#0DB02B") + place(disc("#E05206", 0, 0, 10), 0, 0, 3),
    "nf": _nf,
    "ng": lambda: vs("#008751", WH, "#008751"),
    "ni": _ni,
    "nl": lambda: hs("#AE1C28", WH, "#21468B"),
    "no": lambda: _nordic("#BA0C2F", (WH, H * 4 / 16), ("#00205B", H * 2 / 16)),
    "np": _np,
    "nr": lambda: (
        field("#002B7F") + box("#FFC61E", 0, C - 0.9, W, 1.8) + place(star(WH, 0, 0, 10, 12, inner=0.5), -2, 2, 3)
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
        hs(*(["#ED0000", WH] * 2 + ["#ED0000"])) + hoist_triangle("#0050F0", C) + place(star(WH, 0, 0, 10), -2, 0, 3)
    ),
    "ps": lambda: hs(BK, WH, "#007A3D") + hoist_triangle("#CE1126", SECTION),
    "pt": _portugal,
    "pw": lambda: field("#4AADD6") + place(disc("#FFDE00", 0, 0, 10), -1, 0, 1),
    "py": _py,
    "qa": _qa,
    "ro": lambda: vs("#002B7F", "#FCD116", "#CE1126"),
    "rs": _rs,
    "ru": lambda: hs(WH, "#0039A6", "#D52B1E"),
    "rw": _rw,
    "sa": _sa,
    "sb": _sb,
    "sc": _sc,
    "sd": lambda: hs("#D21034", WH, BK) + hoist_triangle("#007229", SECTION),
    "se": lambda: _nordic("#006AA7", ("#FECC00", H * 2 / 10)),
    "sg": _sg,
    "sh": _sh,
    "si": _si,
    "sk": _sk,
    "sl": lambda: hs("#1EB53A", WH, "#0072C6"),
    "sm": _sm,
    "sn": lambda: vs("#00853F", "#FDEF42", "#E31B23") + place(star("#00853F", 0, 0, 10), 0, 0, 3),
    "so": lambda: field("#4189DD") + place(star(WH, 0, 0, 10), 0, 0, 2),
    "sr": lambda: (
        hs("#377E3F", WH, "#B40A2D", WH, "#377E3F", w=(2, 1, 4, 1, 2)) + place(star("#ECC81D", 0, 0, 10), 0, 0, 2)
    ),
    "ss": _ss,
    "st": _star_pair,
    "sv": _sv,
    "sx": _sx,
    "sy": lambda: hs("#007A3D", WH, BK) + [s for i in (-3, 0, 3) for s in place(star("#CE1126", 0, 0, 10), i, 0, 3)],
    "sz": _eswatini,
}
