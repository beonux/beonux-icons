"""One flag as an SVG: the field set in the round beonux flag.

The shape (docs/adr/0006-world-flags.md, decided by the owner on
2026-12-20): a circle of diameter 22 at the centre of the 24-unit grid,
its field the circle's 22-unit square (``golden.py``), clipped to the
circle, with a 0.5-unit inner rim in neutral grey at 40% so a white or
a black edge still reads on a white or a black surface.
"""

from __future__ import annotations

from .draw import Parts, number
from .golden import R

CX = CY = 12.0
OFFSET = CX - R  # the field's top-left corner on the grid
RIM, RIM_OPACITY, RIM_WIDTH = "#808080", 0.4, 0.5
SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'


def esc(text: str) -> str:
    """Escape text for an SVG <title>."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def circle(inset: float = 0) -> str:
    """The flag circle's attributes, inset by `inset` units."""
    return f'cx="{number(CX)}" cy="{number(CY)}" r="{number(R - inset)}"'


def render(code: str, title: str, parts: Parts, size: int = 24) -> str:
    """The flag `code` at `size` px: field, clip, rim."""
    cid = f"flag-{code}"
    body = "".join(parts)
    rim = (
        f'<circle {circle(RIM_WIDTH / 2)} fill="none" stroke="{RIM}" '
        f'stroke-opacity="{RIM_OPACITY}" stroke-width="{number(RIM_WIDTH)}"/>'
    )
    return (
        f'<svg {SVG_NS} viewBox="0 0 24 24" width="{size}" height="{size}"><title>{esc(title)}</title>'
        f'<defs><clipPath id="{cid}"><circle {circle()}/></clipPath></defs>'
        f'<g clip-path="url(#{cid})"><g transform="translate({number(OFFSET)} {number(OFFSET)})">{body}</g></g>'
        f"{rim}</svg>"
    )
