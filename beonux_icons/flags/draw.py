"""Flag drawing primitives on the flag field.

Every flag is drawn on one field, ``W`` by ``H`` (22 by 22 grid units,
the square of the round flag), from the facts of its construction sheet:
stripe ratios, cross and saltire widths, colours, recomposed for the
circle on the golden ladder of ``golden.py`` (stripes and bands fill the
square; stars, discs and emblems keep their shape). Each primitive
returns a list of SVG elements in field units; a flag is their sum.
"""

from __future__ import annotations

import math

from .golden import MIN_BAND, SECTION, D

W = H = D
Parts = list[str]


def n(v: float) -> str:
    """A coordinate with at most two decimals."""
    text = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if text in {"-0", ""} else text


def pts(points: list[tuple[float, float]]) -> str:
    """Points as an SVG points attribute."""
    return " ".join(f"{n(x)},{n(y)}" for x, y in points)


def poly(c: str, *points: tuple[float, float]) -> Parts:
    """A closed polygon."""
    return [f'<polygon fill="{c}" points="{pts(list(points))}"/>']


def path(c: str, d: str, rule: str = "") -> Parts:
    """Raw path data (emblem silhouettes)."""
    extra = f' fill-rule="{rule}"' if rule else ""
    return [f'<path fill="{c}"{extra} d="{d}"/>']


def box(c: str, x: float, y: float, w: float, h: float) -> Parts:
    """A rectangle."""
    return [f'<rect fill="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>']


def field(c: str) -> Parts:
    """The whole field in one colour."""
    return box(c, 0, 0, W, H)


def disc(c: str, cx: float, cy: float, r: float) -> Parts:
    """A filled circle."""
    return [f'<circle fill="{c}" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"/>']


def ring(c: str, cx: float, cy: float, r: float, t: float) -> Parts:
    """A circle outline of width t centred on radius r."""
    return [f'<circle fill="none" stroke="{c}" stroke-width="{n(t)}" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"/>']


def ellipse(c: str, cx: float, cy: float, rx: float, ry: float) -> Parts:
    """A filled ellipse."""
    return [f'<ellipse fill="{c}" cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}"/>']


def _weights(count: int, weights: tuple[float, ...] | None) -> list[float]:
    """Each stripe's share of the diameter; a stripe thinner than MIN_BAND is widened to it, the rest shrink to fit.

    Equal stripes too many for the floor (Malaysia's 14) stay equal.
    """
    ws = list(weights) if weights else [1.0] * count
    total = sum(ws)
    shares = [w / total for w in ws]
    floor = MIN_BAND / D
    thin = [s < floor for s in shares]
    if any(thin) and not all(thin):
        rest = sum(s for s, t in zip(shares, thin, strict=True) if not t)
        spare = 1 - floor * sum(thin)
        shares = [floor if t else s * spare / rest for s, t in zip(shares, thin, strict=True)]
    return shares


def hs(*colours: str, w: tuple[float, ...] | None = None) -> Parts:
    """Horizontal stripes, top to bottom, with optional relative weights."""
    out, y = [], 0.0
    for c, f in zip(colours, _weights(len(colours), w), strict=True):
        out += box(c, 0, y, W, f * H + 0.01)
        y += f * H
    return out


def vs(*colours: str, w: tuple[float, ...] | None = None) -> Parts:
    """Vertical stripes, hoist to fly, with optional relative weights."""
    out, x = [], 0.0
    for c, f in zip(colours, _weights(len(colours), w), strict=True):
        out += box(c, x, 0, f * W + 0.01, H)
        x += f * W
    return out


def cross(c: str, x: float, t: float, y: float = H / 2, tv: float | None = None) -> Parts:
    """A cross: a vertical bar centred on x and a horizontal bar centred on y."""
    tv = t if tv is None else tv
    return box(c, x - tv / 2, 0, tv, H) + box(c, 0, y - t / 2, W, t)


def nordic(field_c: str, *crosses: tuple[str, float]) -> Parts:
    """A Nordic cross flag: (colour, width in field units) from outer to inner.

    The upright sits on the golden section of the diameter, the bar on the middle.
    """
    out = field(field_c)
    for c, t in crosses:
        out += cross(c, SECTION, t)
    return out


def band(c: str, x0: float, y0: float, x1: float, y1: float, t: float) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """A straight band of width t from (x0, y0) to (x1, y1), extended past both ends."""
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    px, py = -uy * t / 2, ux * t / 2
    ax, ay, bx, by = x0 - ux * 2, y0 - uy * 2, x1 + ux * 2, y1 + uy * 2
    return poly(c, (ax + px, ay + py), (bx + px, by + py), (bx - px, by - py), (ax - px, ay - py))


def saltire(c: str, t: float, x: float = 0, y: float = 0, w: float = W, h: float = H) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """A diagonal cross of width t across a box."""
    return band(c, x, y, x + w, y + h, t) + band(c, x, y + h, x + w, y, t)


def star_points(cx: float, cy: float, r: float, k: int = 5, rot: float = 0, inner: float = 0.382) -> list:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """The vertices of a k-pointed star, first point up then turned by rot degrees."""
    out = []
    for i in range(2 * k):
        a = math.radians(rot - 90 + i * 180 / k)
        rr = r if i % 2 == 0 else r * inner
        out.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return out


def star(c: str, cx: float, cy: float, r: float, k: int = 5, rot: float = 0, inner: float = 0.382) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """A k-pointed star of outer radius r."""
    return poly(c, *star_points(cx, cy, r, k, rot, inner))


def stars_ring(c: str, cx: float, cy: float, rr: float, count: int, r: float, start: float = -90) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """`count` five-pointed stars evenly on a circle (the EU, Kosovo-style rings)."""
    out = []
    for i in range(count):
        a = math.radians(start + i * 360 / count)
        out += star(c, cx + rr * math.cos(a), cy + rr * math.sin(a), r)
    return out


def hoist_triangle(c: str, depth: float, y0: float = 0, y1: float = H) -> Parts:
    """A triangle from the hoist edge to a point `depth` into the field."""
    return poly(c, (0, y0), (depth, (y0 + y1) / 2), (0, y1))


def crescent(c: str, cx: float, cy: float, r: float, dx: float, r2: float, dy: float = 0) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """A crescent: the disc (cx, cy, r) less the disc (cx + dx, cy + dy, r2), as one shape."""
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    a = (r * r - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r * r - a * a, 0.0))
    x1, y1 = cx + a * ux - h * uy, cy + a * uy + h * ux
    x2, y2 = cx + a * ux + h * uy, cy + a * uy - h * ux
    outer, inner = int(a > 0), int(a > d)
    return path(
        c, f"M{n(x1)} {n(y1)}A{n(r)} {n(r)} 0 {outer} 1 {n(x2)} {n(y2)}A{n(r2)} {n(r2)} 0 {inner} 0 {n(x1)} {n(y1)}Z"
    )


def sun(c: str, cx: float, cy: float, r: float, rays: int, ray: float, rot: float = 0) -> Parts:  # noqa: PLR0913, PLR0917 - a shape is its colour and its coordinates
    """A disc with straight triangular rays reaching radius `ray`."""
    return star(c, cx, cy, ray, rays, rot, r / ray * 1.15) + disc(c, cx, cy, r)


def canton(parts: Parts, x: float = 0, y: float = 0, s: float = 0.5) -> Parts:
    """Another flag's parts scaled into a box at (x, y), `s` of the field."""
    return [f'<g transform="translate({n(x)} {n(y)}) scale({n(s)})">{"".join(parts)}</g>']


def turn(parts: Parts, deg: float, cx: float, cy: float) -> Parts:
    """Parts turned by deg degrees about (cx, cy)."""
    return [f'<g transform="rotate({n(deg)} {n(cx)} {n(cy)})">{"".join(parts)}</g>']


def mirror(parts: Parts) -> Parts:
    """Parts mirrored left to right across the field."""
    return [f'<g transform="translate({n(W)} 0) scale(-1 1)">{"".join(parts)}</g>']


def recentre(parts: Parts, cx: float, cy: float, radius: float) -> Parts:
    """Parts drawn around (cx, cy) within `radius`, moved into an emblem's 20-unit box (golden.place)."""
    s = 10 / radius
    return [f'<g transform="scale({s:.4g}) translate({n(-cx)} {n(-cy)})">{"".join(parts)}</g>']
