"""Mimetype glyphs, part four: programs, packages, archives, disks, config.

Family members share a sheet and a hue and differ by a pictorial mark,
never by an extension label.
"""

import math

from .base import Glyph, circ, drawn, poly, rect
from .mimetypes import scaled
from .mimetypes_code import LBRACE, RBRACE


def _hex(cx: float, cy: float, r: float) -> str:
    """A pointy-top hexagon, the shape of a machine part."""
    pts = []
    for i in range(6):
        a = math.radians(60 * i - 90)
        pts += [cx + r * math.cos(a), cy + r * math.sin(a)]
    return poly(*pts, closed=True)


# --- Programs ---------------------------------------------------------------
# Program: a machine part (hex nut) that runs (play).
_RUN = poly(10, 9, 15.2, 12, 10, 15, closed=True)
EXECUTABLE = drawn(
    fill=_hex(12, 12, 8.5),
    line=_RUN,
    small=drawn(fill=_hex(12, 12, 9), dot=_RUN),
)
# Shared library: a cluster of parts other programs take from.
SHAREDLIB = drawn(
    fill=(_hex(8, 8.5, 4.2), _hex(16, 8.5, 4.2), _hex(12, 15.5, 4.2)),
    small=drawn(fill=(_hex(7.5, 8, 4.5), _hex(16.5, 8, 4.5), _hex(12, 16, 4.5))),
)
# Portable app: an app tile in its carry case.
APPIMAGE = drawn(
    fill=rect(4, 7.5, 16, 13, 3.5),
    line="M9 7.5V5.5C9 4.7 9.7 4 10.5 4H13.5C14.3 4 15 4.7 15 5.5V7.5",
    dot=(circ(10, 12, 1.2), circ(14, 12, 1.2), circ(10, 16, 1.2), circ(14, 16, 1.2)),
)
# Firmware (EFI): the chip on its pins.
EFI = drawn(
    fill=rect(7, 7, 10, 10, 1.6),
    line=("M10 4V7M14 4V7", "M10 17V20M14 17V20", "M4 10H7M4 14H7", "M17 10H20M17 14H20"),
    dot=circ(9.6, 9.6, 0.9),
    small=drawn(fill=rect(6.5, 6.5, 11, 11, 2), line="M12 3.5V6.5M12 17.5V20.5M3.5 12H6.5M17.5 12H20.5"),
)

# --- Packages and archives --------------------------------------------------
# Install reference: the carton with an arrow dropping into it.
PACKAGE_INSTALL = drawn(
    fill=rect(4, 11.5, 16, 9, 2),
    line=("M12 3.5V10", poly(9, 7.3, 12, 10.3, 15, 7.3), "M7 17.2H10"),
)
# Zip: the zipper with its pull.
ZIP = drawn(
    fill=rect(10, 13, 4, 7, 1.6),
    line=("M12 3.5V13", "M10 5H12M12 7.3H14M10 9.6H12M12 11.9H14"),
    dot=circ(12, 17.5, 0.8),
    small=drawn(fill=rect(9.5, 12.5, 5, 8, 2), line=("M12 3.5V12.5", "M9.5 5.5H12M12 9H14.5")),
)
# Tar: sheets bundled under one strap, stored, not squeezed.
TAR = drawn(
    fill=(rect(4.5, 5, 15, 4, 1.2), rect(4.5, 10, 15, 4, 1.2), rect(4.5, 15, 15, 4, 1.2)),
    line="M12 3.5V20.5",
)
# Compressed: a slab squeezed between two arrows.
COMPRESSED = drawn(
    fill=rect(4.5, 10, 15, 4, 1.4),
    line=("M12 3.5V7.5", poly(9.5, 5.3, 12, 7.8, 14.5, 5.3), "M12 20.5V16.5", poly(9.5, 18.7, 12, 16.2, 14.5, 18.7)),
)

# --- Images ---------------------------------------------------------------
# Transparency (PNG): the checkerboard showing through the frame.
CHECKER = drawn(
    fill=rect(4, 4, 16, 16, 2.5),
    dot=tuple(rect(6 + 3 * (i % 4), 6 + 3 * (i // 4), 3, 3) for i in range(16) if (i % 4 + i // 4) % 2 == 0),
    small=drawn(fill=rect(4, 4, 16, 16, 2.5), dot=(rect(6.5, 6.5, 5.5, 5.5, 0.6), rect(12, 12, 5.5, 5.5, 0.6))),
)


def _aperture() -> tuple[str, ...]:
    """Six iris blades: each hexagon edge runs on to the lens rim."""
    r_in, r_out, out = 3.6, 8.2, []
    for i in range(6):
        a0, a1 = math.radians(60 * i - 90), math.radians(60 * i - 30)
        x0, y0 = 12 + r_in * math.cos(a0), 12 + r_in * math.sin(a0)
        dx, dy = math.cos(a1) - math.cos(a0), math.sin(a1) - math.sin(a0)
        n = math.hypot(dx, dy)
        dx, dy = dx / n, dy / n
        # distance t along the blade where it meets the rim
        b = (x0 - 12) * dx + (y0 - 12) * dy
        t = -b + math.sqrt(b * b - (r_in * r_in - r_out * r_out))
        out.append(poly(x0, y0, x0 + (t - 0.4) * dx, y0 + (t - 0.4) * dy))
    return tuple(out)


# Raw photo: the camera's iris, straight from the sensor.
APERTURE = drawn(fill=circ(12, 12, 8.5), line=_aperture(), small=drawn(fill=circ(12, 12, 8.5), line=_hex(12, 12, 4)))

# --- Text kinds -------------------------------------------------------------
# Log: a scroll that keeps unrolling.
LOG = drawn(
    fill=(rect(6.5, 5, 11, 14, 0.5), rect(4.5, 3.5, 15, 3.5, 1.75), rect(4.5, 17, 15, 3.5, 1.75)),
    line=("M9 10.2H15", "M9 13.6H13.5"),
)
# E-book: a closed volume standing, its page block showing.
EBOOK = drawn(
    fill="M6.5 4.5C6.5 3.9 6.9 3.5 7.5 3.5H17.5V17H8.3C7.3 17 6.5 17.8 6.5 18.8Z",
    line=("M6.5 18.8C6.5 19.8 7.3 20.5 8.3 20.5H17.5V17", "M10 7.5H14.5"),
)
# Configuration: two switches, one on, one off.
CONFIG = drawn(
    fill=(rect(4, 4.5, 16, 6.5, 3.25), rect(4, 13, 16, 6.5, 3.25)),
    dot=(circ(16.5, 7.75, 1.9), circ(7.5, 16.25, 1.9)),
)


# --- Languages: the braces hold a mark; at small sizes the mark stands alone --


def _gear(cx: float, cy: float, r: float, teeth: int = 8) -> str:
    """A cog outline: `teeth` square teeth on a ring of radius r."""
    pts, step = [], 2 * math.pi / teeth
    for i in range(teeth):
        a = i * step
        for da, rr in ((-0.3, 0.78), (-0.18, 1), (0.18, 1), (0.3, 0.78)):
            pts += [cx + r * rr * math.cos(a + da * step), cy + r * rr * math.sin(a + da * step)]
    return poly(*pts, closed=True)


def _lang(fill=(), line=(), dot=(), k: float = 2.0) -> Glyph:
    """Braces around a mark drawn about (12, 12); small: the mark alone, grown by k."""
    mark = drawn(fill=fill, line=line, dot=dot)
    return drawn(fill=mark.fill, line=(LBRACE, RBRACE, *mark.line), dot=mark.dot, small=scaled(mark, k))


def _turned(pts: tuple[float, ...], deg: float) -> str:
    """A closed polygon turned by deg about (12, 12)."""
    t, out = math.radians(deg), []
    for i in range(0, len(pts), 2):
        x, y = pts[i] - 12, pts[i + 1] - 12
        out += [12 + x * math.cos(t) - y * math.sin(t), 12 + x * math.sin(t) + y * math.cos(t)]
    return poly(*out, closed=True)


def _crescent(cx: float, cy: float, r: float) -> str:
    """A crescent: the disc less an equal disc pushed up and to the right."""
    k = 0.75 * r / math.sqrt(2)  # offset of the cutting disc along each axis
    d = math.hypot(k, k)
    h = math.sqrt(r * r - d * d / 4)
    mx, my = cx + k / 2, cy - k / 2
    ux, uy = -k / d, -k / d  # unit normal to the centre line
    ax, ay, bx, by = mx + h * ux, my + h * uy, mx - h * ux, my - h * uy
    return f"M{ax:.2f} {ay:.2f}A{r} {r} 0 1 0 {bx:.2f} {by:.2f}A{r} {r} 0 0 1 {ax:.2f} {ay:.2f}Z"


# Rust: oxidised machinery, a cog.
RUST = _lang(fill=_gear(12, 12, 3.2, 6), line=circ(12, 12, 1))
# Go: forward motion, a double chevron.
GO = _lang(line=(poly(9.6, 9.5, 12, 12, 9.6, 14.5), poly(12.4, 9.5, 14.8, 12, 12.4, 14.5)))
# JavaScript: the spark that makes the page move.
JAVASCRIPT = _lang(fill=poly(12.8, 8.5, 10, 12.6, 12.3, 12.6, 11.2, 15.5, 14, 11.4, 11.7, 11.4, closed=True))
# TypeScript: the same braces, typed: a tag hung on the value.
TYPESCRIPT = _lang(fill=_turned((9, 10, 12.8, 10, 15, 12, 12.8, 14, 9, 14), -45), dot=circ(12.7, 11.3, 0.7))
# Nix: snow (nix), a six-armed flake.
NIX = _lang(line=("M12 9V15", "M9.4 10.5L14.6 13.5", "M9.4 13.5L14.6 10.5"))
# Lua: the moon (lua), a crescent leaning back, horns up.
LUA = _lang(fill=_crescent(12, 12.4, 3.2), dot=circ(15.3, 8.7, 0.7))
