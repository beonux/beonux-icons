"""Drawing primitives for the guideline figures (tools/guide.py).

A figure is one SVG document: panels, labels, and real icons from the
generator nested at any size. Pixel views read a librsvg render back as
alpha values and draw each pixel as a square, so a figure can show how an
icon lands on the pixel grid. Nothing here is shipped; the figures are
rendered to PNG for the guidelines and published to cloudcdn.pro.
"""

from __future__ import annotations

import re
import shutil
import struct
import subprocess
import zlib
from typing import NamedTuple

from beonux_icons import build, catalog, render
from beonux_icons.catalog.spec import Icon

RSVG = shutil.which("rsvg-convert") or "/usr/bin/rsvg-convert"
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
W, H = 1600, 900  # figure canvas; rendered at 2x
ID = re.compile(r'id="([^"]+)"')
SIZE_ATTR = re.compile(r' width="\d+" height="\d+"')
# (ground, panel, ink, muted) of the two Design System appearances.
LIGHT = ("#FBF8F3", "#F2ECE3", "#2A2320", "#695C53")
DARK = ("#0D0D18", "#16172A", "#F1F0F8", "#A9A7C0")
VARIANTS = {v.name: v for v in build.variants()}
REGISTRY = catalog.load()


def find(ctx: str, name: str) -> Icon:
    """A catalogued icon, through its alias if it has one; a missing name stops
    the figure instead of leaving a gap."""
    target = REGISTRY.aliases.get(ctx, {}).get(name)
    if target:
        other, _, base = target.rpartition("/")
        return REGISTRY.entries[other or ctx][base]
    return REGISTRY.entries[ctx][name]


def icon_svg(icon: Icon, size: int, variant: str = "Beonux", mirror: bool = False) -> str:
    """The icon as the named theme draws it, following the theme's inheritance."""
    chain = [variant] + [n for n in VARIANTS[variant].inherits.split(",") if n in VARIANTS]
    for name in chain:
        v = VARIANTS[name]
        if icon.kind in v.kinds and (full := build._full_renderer(icon, v)) is not None:
            return full(size, mirror)
    return render.symbolic(icon.symbolic_glyph, size, icon.title, mirror)


def nest(svg: str, prefix: str, at: tuple[float, float], size: float) -> str:
    """Place an icon SVG at `at`, drawn `size` px wide, with ids made unique."""
    x, y = at
    for old in set(ID.findall(svg)):
        svg = (
            svg.replace(f'id="{old}"', f'id="{prefix}{old}"')
            .replace(f"url(#{old})", f"url(#{prefix}{old})")
            .replace(f'href="#{old}"', f'href="#{prefix}{old}"')
        )
    svg = SIZE_ATTR.sub("", svg, count=1)
    return (
        svg.replace("<svg ", f'<svg x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" ', 1)
        .replace(f"{render.SVG_NS} ", "")
        .replace(render.XLINK_NS + " ", "")
        .rstrip("\n")
    )


class Style(NamedTuple):
    """How a line of text is set."""

    fill: str
    size: float = 20
    weight: int = 500
    anchor: str = "middle"


def text(s: str, at: tuple[float, float], style: Style) -> str:
    """One line of text."""
    return (
        f'<text x="{at[0]:g}" y="{at[1]:g}" font-family="{FONT}" font-size="{style.size:g}" '
        f'font-weight="{style.weight}" fill="{style.fill}" text-anchor="{style.anchor}">{render.esc(s)}</text>'
    )


def panel(box: tuple[float, float, float, float], fill: str, r: float = 28) -> str:
    """A rounded panel; box is (x, y, width, height)."""
    x, y, w, h = box
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"/>'


def line(a: tuple[float, float], b: tuple[float, float], stroke: str, width: float = 1.5) -> str:
    """A straight rule from a to b."""
    return (
        f'<line x1="{a[0]:g}" y1="{a[1]:g}" x2="{b[0]:g}" y2="{b[1]:g}" stroke="{stroke}" '
        f'stroke-width="{width:g}" stroke-linecap="round"/>'
    )


def document(body: str, ground: str, w: int = W, h: int = H) -> str:
    """A whole figure."""
    return (
        f'<svg {render.SVG_NS} {render.XLINK_NS} viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<rect width="{w}" height="{h}" fill="{ground}"/>{body}</svg>\n'
    )


# --- pixel views ----------------------------------------------------------
def _unfilter(kind: int, line_: bytearray, prev: bytes, bpp: int) -> None:
    for i in range(len(line_)):
        a = line_[i - bpp] if i >= bpp else 0
        b = prev[i]
        c = prev[i - bpp] if i >= bpp else 0
        if kind == 1:
            line_[i] = (line_[i] + a) & 255
        elif kind == 2:  # noqa: PLR2004 - PNG filter types are numbered 0..4
            line_[i] = (line_[i] + b) & 255
        elif kind == 3:  # noqa: PLR2004
            line_[i] = (line_[i] + (a + b) // 2) & 255
        elif kind == 4:  # noqa: PLR2004
            line_[i] = (line_[i] + _paeth(a, b, c)) & 255


def _paeth(a: int, b: int, c: int) -> int:
    pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def _chunks(data: bytes) -> tuple[int, bytes]:
    i, width, idat = 8, 0, b""
    while i < len(data):
        (length,) = struct.unpack(">I", data[i : i + 4])
        kind, body = data[i + 4 : i + 8], data[i + 8 : i + 8 + length]
        if kind == b"IHDR":
            width = struct.unpack(">I", body[:4])[0]
        elif kind == b"IDAT":
            idat += body
        i += 12 + length
    return width, idat


def alpha(svg: str, size: int) -> list[list[float]]:
    """Per-pixel coverage (0..1) of an icon rendered by librsvg at `size` px."""
    cmd = [RSVG, "-w", str(size), "-h", str(size)]
    png = subprocess.run(cmd, input=svg.encode(), capture_output=True, check=True)  # noqa: S603 - fixed local tool, our own SVG
    width, idat = _chunks(png.stdout)
    raw, stride, rows, prev, p = zlib.decompress(idat), width * 4, [], bytes(width * 4), 0
    while p < len(raw):
        kind, line_ = raw[p], bytearray(raw[p + 1 : p + 1 + stride])
        _unfilter(kind, line_, prev, 4)
        rows.append([line_[i + 3] / 255 for i in range(0, stride, 4)])
        prev, p = bytes(line_), p + 1 + stride
    return rows


def pixel_view(cover: list[list[float]], at: tuple[float, float], cell: float, ink: str, grid: str) -> str:
    """Draw each pixel as a square of `ink` at its coverage, on a faint grid."""
    (x, y), n = at, len(cover)
    out = [f'<rect x="{x:g}" y="{y:g}" width="{n * cell:g}" height="{n * cell:g}" fill="#FFFFFF"/>']
    for r, row in enumerate(cover):
        for c, a in enumerate(row):
            if a > 0.01:  # noqa: PLR2004 - skip empty pixels
                out.append(
                    f'<rect x="{x + c * cell:g}" y="{y + r * cell:g}" width="{cell:g}" height="{cell:g}" '
                    f'fill="{ink}" fill-opacity="{a:.3f}"/>'
                )
    for k in range(n + 1):
        out.append(line((x + k * cell, y), (x + k * cell, y + n * cell), grid, 1))
        out.append(line((x, y + k * cell), (x + n * cell, y + k * cell), grid, 1))
    return "".join(out)
