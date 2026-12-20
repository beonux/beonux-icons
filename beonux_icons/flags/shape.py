"""One flag as an SVG: the field set in the beonux flag shape.

The shape (docs/adr/0006-flags.md): a 4:3 rounded rectangle on the
24-unit grid, 22 by 16.5 units at (1, 3.75), corner radius 1.5, with a
0.5-unit inner hairline in neutral grey at 40% so a white or black edge
still reads on a white or a black surface. The field (32 by 24 units) is
scaled into it and clipped to the corners.
"""

from __future__ import annotations

from .draw import Parts, W, n

X, Y, FW, FH, RADIUS = 1.0, 3.75, 22.0, 16.5, 1.5
RIM, RIM_OPACITY, RIM_WIDTH = "#808080", 0.4, 0.5
SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'


def esc(text: str) -> str:
    """Escape text for an SVG <title>."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def frame(inset: float = 0) -> str:
    """The flag shape's rectangle attributes, inset by `inset` units."""
    r = RADIUS - inset
    return f'x="{n(X + inset)}" y="{n(Y + inset)}" width="{n(FW - 2 * inset)}" height="{n(FH - 2 * inset)}" rx="{n(r)}"'


def render(code: str, title: str, parts: Parts, size: int = 24) -> str:
    """The flag `code` at `size` px: field, clip, rim."""
    cid = f"flag-{code}"
    body = "".join(parts)
    rim = (
        f'<rect {frame(RIM_WIDTH / 2)} fill="none" stroke="{RIM}" '
        f'stroke-opacity="{RIM_OPACITY}" stroke-width="{n(RIM_WIDTH)}"/>'
    )
    return (
        f'<svg {SVG_NS} viewBox="0 0 24 24" width="{size}" height="{size}"><title>{esc(title)}</title>'
        f'<defs><clipPath id="{cid}"><rect {frame()}/></clipPath></defs>'
        f'<g clip-path="url(#{cid})"><g transform="translate({n(X)} {n(Y)}) scale({FW / W:g})">{body}</g></g>'
        f"{rim}</svg>"
    )
