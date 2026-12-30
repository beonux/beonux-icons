"""Render one meaning in each style of the web family (docs/STYLES.md).

* ``line``: the catalogue Symbol, stroked 1.5 grid units in
  ``currentColor`` (1.25 px at 16 px), round caps and joins.
* ``duotone``: the line drawing over its tone, ``currentColor`` at
  ``TONE`` opacity in a ``bx-tone`` group a page may restyle.
* ``solid``: one filled ``currentColor`` outline: bodies, details and
  2-unit strokes united, knock-outs subtracted (picosvg's path booleans).
* ``flat``: the same outlines in the hue's two stops (``flat_inks``):
  body in the top stop, details and strokes in the deep stop. No
  outline, plate, gradient or sheen.

Every style is drawn at 24 px from the full drawing and at 16 px from
its ``small`` drawing where it has one, fitted to the pixel grid at both
(``beonux_icons.fit``): strokes of the line style onto pixel centres,
edges of the filled styles onto pixel edges.
"""

from __future__ import annotations

from dataclasses import replace
from functools import cache

from picosvg import svg_pathops as ops
from picosvg.svg_types import SVGPath

from .. import fit, palette, render
from ..glyphs.base import Glyph, _number
from .model import Duotone, Fill

STYLES = ("line", "solid", "duotone", "flat")
SIZES = (24, 16)  # px: the full drawing, and the small one for 20 px and below
WEIGHT = 2.0  # grid units: open strokes and knock-outs of solid and flat
TONE = 0.3  # opacity of the duotone's secondary tone
TOLERANCE = 0.02  # grid units: curve flattening of the path booleans
FLAT_CONTRAST = 3.0  # each card holds one flat stop at 3:1 (graphical objects)
FLAT_HUES = tuple(h for h in palette.HUE if h not in ("neutral-dark", "neutral-light"))
NONZERO = "nonzero"


def _cmds(d: str) -> list:
    path = SVGPath(d=d).absolute(inplace=False).explicit_lines(inplace=False)
    return list(path.arcs_to_cubics(inplace=False).as_cmd_seq())


def _stroke(d: str) -> list:
    return list(ops.stroke(_cmds(d), "round", "round", WEIGHT, 4, TOLERANCE))


def _union(seqs: list[list]) -> list:
    return list(ops.union(seqs, [NONZERO] * len(seqs))) if seqs else []


def _minus(shape: list, cuts: list[list]) -> list:
    if not shape or not cuts:
        return shape
    return list(ops.difference([shape, *cuts], [NONZERO] * (len(cuts) + 1)))


def path_data(cmds: list) -> str:
    """Compact path data, two decimals, contours in a fixed order."""
    contours: list[str] = []
    for cmd, args in cmds:
        text = cmd + " ".join(_number(v) for v in args)
        if cmd == "M" or not contours:
            contours.append(text)
        else:
            contours[-1] += text
    return "".join(sorted(contours))


def _fitted(art: Fill, size: int) -> Fill:
    """Snap every straight edge and every 2-unit stroke's centre to a pixel edge."""
    parts = (art.body, art.soft, art.detail, art.line, art.cut, art.hole)
    flat = tuple(d for p in parts for d in p)
    moved = fit.fitted(Glyph(dot=flat), size).dot
    out, i = [], 0
    for p in parts:
        out.append(moved[i : i + len(p)])
        i += len(p)
    return Fill(*out)


def _pick(art, size: int):
    return art.small if size < SIZES[0] and art.small is not None else art


@cache
def outlines(art: Fill, size: int, merged: bool = False) -> tuple[str, ...]:
    """(body, detail) outlines of a flat drawing at `size` px, or (solid,) when
    `merged`: knock-outs removed, strokes outlined at the solid weight."""
    art = _fitted(_pick(art, size), size)
    cuts = [_stroke(d) for d in art.cut] + [_cmds(d) for d in art.hole]
    body = [_cmds(d) for d in art.body] + [_stroke(d) for d in art.soft]
    detail = [_cmds(d) for d in art.detail] + [_stroke(d) for d in art.line]
    if merged:
        return (path_data(_minus(_union(body + detail), cuts)),)
    return path_data(_minus(_union(body), cuts)), path_data(_minus(_union(detail), cuts))


def _doc(size: int, title: str, body: str, attrs: str = "") -> str:
    return (
        f'<svg {render.SVG_NS} viewBox="0 0 24 24" width="{size}" height="{size}"{attrs}>'
        f"<title>{render.esc(title)}</title>{body}</svg>\n"
    )


def line(glyph: Glyph, size: int, title: str) -> str:
    """The line style: the Symbol, full drawing at 24 px, small one at 16."""
    return render.symbolic(glyph if size < SIZES[0] else replace(glyph, small=None), size, title)


def duotone(glyph: Glyph, art: Duotone, size: int, title: str) -> str:
    """The line style over its tone (one colour, two opacities)."""
    svg = line(glyph, size, title)
    tone_art = _pick(art, size)
    drawn = glyph.small if size < SIZES[0] and glyph.small is not None else glyph
    tone = fit.carried(drawn, size, tone_art.tone)
    group = (
        f'<g class="bx-tone" fill="currentColor" stroke="none" opacity="{TONE}">'
        + "".join(f'<path d="{d}"/>' for d in tone)
        + "</g>"
    )
    return svg.replace("</title>", "</title>" + group, 1)


def solid(art: Fill, size: int, title: str) -> str:
    """The solid style: one filled outline in currentColor."""
    (whole,) = outlines(art, size, merged=True)
    return _doc(size, title, f'<path d="{whole}"/>', ' fill="currentColor" fill-rule="evenodd"')


def flat_inks(hue: str) -> tuple[str, str]:
    """(top, deep): the hue's two stops, the deep one darkened until it reaches
    3:1 on the Porcelain card and the top one lightened until it reaches 3:1 on
    the Dusk card, so each ground holds one stop at the graphical-object bar."""
    top, deep, _ = palette.ceramic(hue)
    light, dark = palette.THEMES["light"]["surface-card"], palette.THEMES["dark"]["surface-card"]
    return palette.ink_off(top, dark, FLAT_CONTRAST), palette.ink_on(deep, light, FLAT_CONTRAST)


def flat(art: Fill, hue: str, size: int, title: str) -> str:
    """The flat style: body in the top stop, details in the deep stop."""
    body, detail = outlines(art, size)
    top, deep = flat_inks(hue)
    paths = "".join(f'<path fill="{ink}" d="{d}"/>' for ink, d in ((top, body), (deep, detail)) if d)
    return _doc(size, title, paths, ' fill-rule="evenodd"')
