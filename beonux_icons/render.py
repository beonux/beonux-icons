"""SVG renderers for every tier. Each takes one Glyph source.

* ``ceramic``: launchable app icons (Iconography, Ceramic).
* ``badge``: Settings panes: a Symbol on a flat hue squircle (sidebar art).
* ``device``: hardware as a plate-less glazed object (never a squircle).
* ``emblem``: a filled circular badge with a white rim, for file corners.
* ``mono``: the Mono / Tinted appearance of a Ceramic icon.
* ``folder``: places (Iconography, Folders).
* ``document``: mimetypes (proposed; docs/DESIGN-DELTA.md).
* ``symbolic``: `-symbolic` icons (Iconography, Symbols).
* ``status``: full-colour status art, a Symbol in a status token colour.
* ``edged``: a Symbol for both themes at once, an accent line with a light edge.

Every renderer takes ``mirror=True`` for the `-rtl` twin.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import fit, geometry, palette
from .glyphs.base import Glyph

SVG_NS = 'xmlns="http://www.w3.org/2000/svg"'
XLINK_NS = 'xmlns:xlink="http://www.w3.org/1999/xlink"'
CAPS = 'stroke-linecap="round" stroke-linejoin="round"'
SMALL = 32  # px: at and below this, strokes thicken to 2.0 grid units
TINY = 24  # px: at and below this, hand-simplified glyphs are used
MIN_CONTRAST = 3.0  # glyphs and marks against their ground
MIRROR = " translate(24 0) scale(-1 1)"


@dataclass(frozen=True)
class Style:
    """How a glyph is inked inside an icon."""

    colour: str
    stroke: float
    glaze: float = 0.18
    shadow: bool = True
    opacity: float = 1.0


def esc(text: str) -> str:
    """Escape text for an SVG <title>."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pick(glyph: Glyph, size: int) -> Glyph:
    """Use the hand-simplified drawing at 24 px and below when present."""
    return glyph.small if (size <= TINY and glyph.small is not None) else glyph


def glyph_body(glyph: Glyph, style: Style) -> str:
    """Glazed fills, open lines and solid dots of a glyph."""
    parts = []
    if glyph.fill:
        paths = "".join(f'<path d="{d}"/>' for d in glyph.fill)
        glaze = f'fill="{style.colour}" fill-opacity="{style.glaze}"' if style.glaze else 'fill="none"'
        parts.append(f"<g {glaze}>{paths}</g>")
    if glyph.line:
        parts.append('<g fill="none">' + "".join(f'<path d="{d}"/>' for d in glyph.line) + "</g>")
    if glyph.dot:
        dots = "".join(f'<path d="{d}"/>' for d in glyph.dot)
        alpha = f' fill-opacity="{style.opacity}"' if style.opacity < 1 else ""
        parts.append(f'<g fill="{style.colour}"{alpha} stroke="none">{dots}</g>')
    return "".join(parts)


def _doc(size: int, title: str, defs: str, body: str) -> str:
    xlink = f" {XLINK_NS}" if "xlink:" in defs + body else ""
    return (
        f'<svg {SVG_NS}{xlink} viewBox="0 0 128 128" width="{size}" height="{size}">'
        f"<title>{esc(title)}</title><defs>{defs}</defs>{body}</svg>\n"
    )


def _gradient(gid: str, stops: list[tuple[str, str, float]], horizontal: bool = False) -> str:
    x2, y2 = ("1", "1") if horizontal else ("0", "1")
    inner = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a < 1 else "") + "/>" for o, c, a in stops
    )
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{inner}</linearGradient>'


DROP = '<filter id="drop" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="3"/></filter>'
GLYPH_SHADOW = (
    '<filter id="gs" x="-20%" y="-20%" width="140%" height="140%">'
    '<feDropShadow dx="0" dy="1" stdDeviation="1" flood-color="#000000" flood-opacity="0.22"/></filter>'
)
SHEEN = (
    '<radialGradient id="sheen" cx="64" cy="31" r="62" gradientUnits="userSpaceOnUse" '
    'gradientTransform="translate(0 31) scale(1 0.62) translate(0 -31)">'
    '<stop offset="0" stop-color="#FFFFFF" stop-opacity="0.16"/>'
    '<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>'
)
CERAMIC_RIM = [("0", "#FFFFFF", 0.28), ("0.35", "#FFFFFF", 0.04), ("1", "#000000", 0.26)]
# PROPOSED (Dusk): light all round, for tiles too dark to show their edge
# on a dark surface (palette.light_rim). Measured on the Terminal tile.
DUSK_RIM = [("0", "#FFFFFF", 0.34), ("0.35", "#FFFFFF", 0.14), ("1", "#FFFFFF", 0.18)]


def _ceramic_defs(top: str, bottom: str, tile: str, theme: str = "light") -> str:
    rim = DUSK_RIM if palette.light_rim(bottom, theme) else CERAMIC_RIM
    return (
        _gradient("bg", [("0", top, 1), ("1", bottom, 1)])
        + SHEEN
        + _gradient("rim", rim)
        + DROP
        + GLYPH_SHADOW
        + f'<path id="tile" d="{tile}"/><clipPath id="clip"><use xlink:href="#tile"/></clipPath>'
    )


def _glyph_group(glyph: Glyph, style: Style, transform: str, mirror: bool) -> str:
    shadow = ' filter="url(#gs)"' if style.shadow else ""
    transform += MIRROR if mirror else ""
    return (
        f'<g transform="{transform}" stroke="{style.colour}" stroke-width="{style.stroke}" '
        f"{CAPS}{shadow}>{glyph_body(glyph, style)}</g>"
    )


RIM_SCALE = 53.3 / 54  # rim = tile inset 0.7
RIM_USE = (
    f'<use xlink:href="#tile" transform="translate(64 64) scale({RIM_SCALE:.5f}) translate(-64 -64)" '
    f'fill="none" stroke="url(#rim)" stroke-width="{1.4 / RIM_SCALE:.4f}"/>'
)


def _tile(sheen: bool) -> str:
    gloss = '<rect width="128" height="128" fill="url(#sheen)" clip-path="url(#clip)"/>' if sheen else ""
    return (
        '<use xlink:href="#tile" transform="translate(0 3)" fill="#000000" fill-opacity="0.22" filter="url(#drop)"/>'
        f'<use xlink:href="#tile" fill="url(#bg)"/>{gloss}' + RIM_USE
    )


# The golden ratio sizes a tile (the owner's decision, 2026-12-27): the tile is
# 108 units, its margin 10 (the fifth golden step) and the drawing's box 67 (the
# first). Golden.lean proves the three steps. The box is GRID units of `GOLDEN`.
GRID = 24
GOLDEN = round(2 * geometry.HALF * 0.618034 / GRID, 3)
# (scale, stroke) of a tile glyph per size. The hand-tuned small sizes draw the
# (simplified) glyph larger and heavier so it survives as a mark, not a speck.
TILE_GLYPH = ((16, 3.35, 2.4), (24, 3.05, 2.15), (32, GOLDEN, 2.0))


def tile_glyph(size: int) -> tuple[str, float]:
    """(transform, stroke) for a tile glyph at `size` px."""
    scale, stroke = GOLDEN, 1.65
    for limit, s_, w in TILE_GLYPH:
        if size <= limit:
            scale, stroke = s_, w
            break
    offset = 64 - 12 * scale
    return f"translate({offset:.4g} {offset:.4g}) scale({scale})", stroke


def ceramic(  # noqa: PLR0913, PLR0917 - hue, size, mirror and theme are all independent
    glyph: Glyph, hue: str, title: str, size: int = 128, mirror: bool = False, theme: str = "light"
) -> str:
    """A Ceramic app icon on the n = 5 superellipse tile."""
    top, bottom, ink = palette.ceramic(hue, theme)
    transform, stroke = tile_glyph(size)
    style = Style(ink, stroke, shadow=size > TINY)
    body = _tile(sheen=True) + _glyph_group(pick(glyph, size), style, transform, mirror)
    return _doc(size, title, _ceramic_defs(top, bottom, geometry.squircle(), theme), body)


def mono(  # noqa: PLR0913, PLR0917 - theme, tint, size and mirror are all independent
    glyph: Glyph, title: str, theme: str, tinted: bool, size: int = 128, mirror: bool = False
) -> str:
    """Mono / Tinted appearance: control-off tile, glyph in text-primary or accent."""
    t = palette.THEMES[theme]
    ground = palette.composite(*t["control-off"], t["surface-card"])
    ink = t["accent"] if tinted else t["text-primary"]
    transform, stroke = tile_glyph(size)
    style = Style(ink, stroke, shadow=False)
    body = _tile(sheen=False) + _glyph_group(pick(glyph, size), style, transform, mirror)
    return _doc(size, title, _ceramic_defs(ground, ground, geometry.squircle(), theme), body)


FOLDER_BACK = (
    "M14 34C14 29.6 17.6 26 22 26H48C50.6 26 53 27.3 54.4 29.4L58 34H106"
    "C110.4 34 114 37.6 114 42V96C114 100.4 110.4 104 106 104H22C17.6 104 14 100.4 14 96Z"
)
FOLDER_FRONT = (
    "M14 48C14 43.6 17.6 40 22 40H106C110.4 40 114 43.6 114 48V96C114 100.4 110.4 104 106 104H22"
    "C17.6 104 14 100.4 14 96Z"
)
FOLDER_EDGE = "M14 48C14 43.6 17.6 40 22 40H106C110.4 40 114 43.6 114 48"
# Open folder: the front panel tips forward and a porcelain sheet shows.
FOLDER_OPEN_FRONT = (
    "M10 56C9.4 51.6 12.6 48 17 48H111C115.4 48 118.6 51.6 118 56L114 96C113.6 100.4 110.4 104 106 104H22"
    "C17.6 104 14.4 100.4 14 96Z"
)
FOLDER_OPEN_EDGE = "M10 56C9.4 51.6 12.6 48 17 48H111C115.4 48 118.6 51.6 118 56"
FOLDER_SHEET = "M24 34H104V70H24Z"
FOLDER_RIM = [("0", "#FFFFFF", 0.45), ("0.3", "#FFFFFF", 0)]


def _folder_defs(c: dict[str, str]) -> str:
    return (
        _gradient("back", [("0", c["back_top"], 1), ("1", c["back"], 1)])
        + _gradient("front", [("0", c["front_top"], 1), ("1", c["front_bottom"], 1)])
        + _gradient("rim", FOLDER_RIM)
        + DROP
    )


@dataclass(frozen=True)
class Emboss:
    """A folder glyph.

    ``native`` glyphs are drawn at folder scale (the shipped seven);
    library glyphs are shrunk to the same footprint.
    """

    glyph: Glyph
    native: bool = False


EMBOSS_MIN = 24  # px: below this the emboss is mush; the folder colour and shape carry it


def _emboss(e: Emboss | None, colour: str, size: int, mirror: bool) -> str:
    if e is None or size < EMBOSS_MIN or not (e.glyph.fill or e.glyph.line or e.glyph.dot):
        return ""
    weight = 1.15 if size > TINY else 1.5
    if e.native:
        transform, stroke = "translate(64 72) scale(4.2) translate(-12 -12.4)", weight
    else:
        transform, stroke = "translate(64 73) scale(1.8) translate(-12 -12)", weight * 4.2 / 1.8
    transform += MIRROR if mirror else ""
    style = Style(colour, stroke, glaze=0, shadow=False, opacity=0.55)
    return (
        f'<g transform="{transform}" stroke="{colour}" stroke-opacity="0.55" stroke-width="{stroke:.3g}" '
        f'{CAPS} fill="none">{glyph_body(pick(e.glyph, size), style)}</g>'
    )


def folder(  # noqa: PLR0913, PLR0917 - one argument per Icon field the folder tier reads
    emboss: Emboss | None,
    title: str,
    preset: str | None = None,
    size: int = 128,
    open_: bool = False,
    mirror: bool = False,
    theme: str = "light",
) -> str:
    """A Ceramic folder in the folder blues, or in an accent preset's colours."""
    c = palette.folder_colours_for(preset, theme)
    front, edge = (FOLDER_OPEN_FRONT, FOLDER_OPEN_EDGE) if open_ else (FOLDER_FRONT, FOLDER_EDGE)
    sheet = f'<path d="{FOLDER_SHEET}" fill="#FBF8F3" transform="rotate(-3 64 52)"/>' if open_ else ""
    body = (
        f'<path d="{FOLDER_BACK}" transform="translate(0 3)" fill="#000000" fill-opacity="0.22" filter="url(#drop)"/>'
        f'<path d="{FOLDER_BACK}" fill="url(#back)"/>{sheet}'
        f'<path d="{front}" fill="url(#front)"/>'
        f'<path d="{edge}" fill="none" stroke="url(#rim)" stroke-width="1.4"/>'
        + _emboss(emboss, c["glyph"], size, mirror)
    )
    return _doc(size, title, _folder_defs(c), body)


# Document sheet: portrait keyline 16 x 20 -> 80 x 100 on the 128 canvas.
SHEET = "M30 14H82L106 38V106C106 110.4 102.4 114 98 114H30C25.6 114 22 110.4 22 106V22C22 17.6 25.6 14 30 14Z"
SHEET_RIM = (
    "M30 14.7H81.7L105.3 38.3V106C105.3 110 102 113.3 98 113.3H30C26 113.3 22.7 110 22.7 106V22"
    "C22.7 18 26 14.7 30 14.7Z"
)
FOLD = "M82 14V31C82 34.9 85.1 38 89 38H106Z"
PAPER_RIM = [("0", "#FFFFFF", 0.9), ("0.35", "#FFFFFF", 0), ("1", "#000000", 0.14)]
# The hue band along the foot of the sheet: the type's colour reads even at 16 px.
BAND = "M22 92H106V106C106 110.4 102.4 114 98 114H30C25.6 114 22 110.4 22 106Z"
BAND_SMALL = "M22 84H106V106C106 110.4 102.4 114 98 114H30C25.6 114 22 110.4 22 106Z"


def _document_defs(top: str, bottom: str, theme: str) -> str:
    hi, lo = palette.PAPER[theme]
    return (
        _gradient("paper", [("0", hi, 1), ("1", lo, 1)])
        + _gradient("fold", [("0", top, 1), ("1", bottom, 1)], horizontal=True)
        + _gradient("band", [("0", top, 1), ("1", bottom, 1)])
        + _gradient("rim", PAPER_RIM)
        + DROP
    )


# At list sizes the white sheet vanishes on a light card, so the rim becomes
# a keyline: about 0.6 px of 30% black at 16 px, 0.5 px at 24 px.
SHEET_KEYLINE = {16: 4.8, 24: 2.8}


def _sheet_edge(size: int) -> str:
    width = next((w for limit, w in sorted(SHEET_KEYLINE.items()) if size <= limit), None)
    if width is None:
        return f'<path d="{SHEET_RIM}" fill="none" stroke="url(#rim)" stroke-width="1.4"/>'
    return f'<path d="{SHEET}" fill="none" stroke="#000000" stroke-opacity="0.3" stroke-width="{width}"/>'


def _document_layout(size: int) -> tuple[float, float, float, str]:
    """(stroke, scale, centre y, band) per size: heavier strokes, clear of the fold and the band."""
    if size <= TINY:
        return 2.1, 2.6, 58.0, BAND_SMALL
    if size <= SMALL:
        return 1.9, 2.6, 58.0, BAND_SMALL
    return 1.6, 2.6, 56.0, BAND


def document(  # noqa: PLR0913, PLR0917 - hue, size, mirror and theme are all independent
    glyph: Glyph, hue: str, title: str, size: int = 128, mirror: bool = False, theme: str = "light"
) -> str:
    """A mimetype: porcelain sheet, hue fold and foot band, glyph in the hue's deep tone."""
    top, bottom, _ = palette.ceramic(hue, theme)
    ink = palette.ink_on(bottom, palette.PAPER[theme][1], MIN_CONTRAST)
    stroke, scale, cy, band = _document_layout(size)
    transform = f"translate(64 {cy}) scale({scale}) translate(-12 -12)"
    body = (
        f'<path d="{SHEET}" transform="translate(0 3)" fill="#000000" fill-opacity="0.2" filter="url(#drop)"/>'
        f'<path d="{SHEET}" fill="url(#paper)"/><path d="{band}" fill="url(#band)"/>'
        + _sheet_edge(size)
        + f'<path d="{FOLD}" fill="url(#fold)"/>'
        + _glyph_group(pick(glyph, size), Style(ink, stroke, shadow=False), transform, mirror)
    )
    return _doc(size, title, _document_defs(top, bottom, theme), body)


def _symbol_art(glyph: Glyph, size: int, mirror: bool) -> tuple[float, str]:
    """(stroke, paths) of a Symbol in currentColor, fitted to the pixel grid (`fit`)."""
    stroke = 1.5 if size >= TINY else 1.25 * 24 / 16
    art = fit.fitted(pick(glyph, size), size)
    paths = "".join(f'<path d="{d}"/>' for d in art.fill + art.line)
    dots = "".join(f'<path d="{d}"/>' for d in art.dot)
    body = paths + (f'<g fill="currentColor" stroke="none">{dots}</g>' if dots else "")
    if mirror:
        body = f'<g transform="{MIRROR.strip()}">{body}</g>'
    return stroke, body


def _symbol_doc(size: int, stroke: float, title: str, body: str) -> str:
    return (
        f'<svg {SVG_NS} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" '
        f'stroke="currentColor" stroke-width="{stroke:.4g}" {CAPS}><title>{esc(title)}</title>'
        f"{body}</svg>\n"
    )


def symbolic(glyph: Glyph, size: int, title: str, mirror: bool = False) -> str:
    """A freedesktop `-symbolic` icon: currentColor strokes, no fills but dots.

    Stroke 1.5 px at 24 px and above, 1.25 px at 16 px (1.875 grid units).
    At 16 and 24 px the drawing is fitted to the pixel grid (`fit`).
    """
    stroke, body = _symbol_art(glyph, size, mirror)
    return _symbol_doc(size, stroke, title, body)


EDGE = 0.9  # px of light edge on each side of an edged line, at 16 and 24 px


def edged(glyph: Glyph, size: int, title: str, mirror: bool = False) -> str:
    """A Symbol that reads on light and on dark: an accent line with a light edge.

    No single colour holds 3:1 on every row of both themes, so the line
    carries the light rows and its edge the dark ones. It is the same file
    in both themes, for a program that keeps its icons when the theme changes.
    """
    ink, edge = palette.EDGED
    stroke, body = _symbol_art(glyph, size, mirror)
    wide = stroke + 2 * EDGE * 24 / min(size, TINY)
    under = f'<g stroke="{edge}" stroke-width="{wide:.4g}">{body.replace("currentColor", edge)}</g>'
    return _symbol_doc(size, stroke, title, under + body).replace("currentColor", ink)


def status(  # noqa: PLR0913, PLR0917 - token, theme, size and mirror are all independent
    glyph: Glyph, token: str, theme: str, size: int, title: str, mirror: bool = False
) -> str:
    """Full-colour status art: the Symbol inked in a theme token, or a literal `#rrggbb`
    (an accent preset's accent)."""
    colour = token if token.startswith("#") else palette.THEMES[theme][token]
    return symbolic(glyph, size, title, mirror).replace("currentColor", colour)


def badge(  # noqa: PLR0913, PLR0917 - hue, size, mirror and theme are all independent
    glyph: Glyph, hue: str, title: str, size: int = 128, mirror: bool = False, theme: str = "light"
) -> str:
    """A Settings pane: the glyph in white on a flat hue squircle.

    Flatter than Ceramic (no sheen, no glyph glaze, a soft contact shadow)
    and with a larger glyph, so it reads at sidebar size (28 px). The
    squircle still means "a place you open", never a launchable app tile
    in the dock: badges live in the Settings sidebar and menus.
    """
    top, bottom, ink = palette.badge(hue)
    scale, stroke = (3.5, 2.6) if size <= TINY else (3.1667, 1.9 if size > SMALL else 2.2)
    offset = 64 - 12 * scale
    style = Style(ink, stroke, glaze=0, shadow=False)
    body = (
        '<use xlink:href="#tile" transform="translate(0 1.5)" fill="#000000" fill-opacity="0.16" filter="url(#drop)"/>'
        '<use xlink:href="#tile" fill="url(#bg)"/>'
        + RIM_USE
        + _glyph_group(pick(glyph, size), style, f"translate({offset:.4g} {offset:.4g}) scale({scale})", mirror)
    )
    return _doc(size, title, _ceramic_defs(top, bottom, geometry.squircle(), theme), body)


DEVICE_BODY = [("0", "#F4F6F9", 1), ("0.55", "#D5DAE2", 1), ("1", "#A9B1BE", 1)]
DEVICE_EDGE = "#434C5A"  # ceramic-hardware-bottom
DEVICE_INK = "#2A303C"  # ceramic-terminal-top


def device(  # noqa: PLR0913, PLR0917 - size, mirror and theme are all independent
    glyph: Glyph, title: str, size: int = 128, mirror: bool = False, theme: str = "light", sym: Glyph | None = None
) -> str:
    """Hardware as a glazed object with no plate: closed shapes become a
    satin-silver body with a graphite edge; lines and dots are graphite detail.

    Detail lines carry a soft white halo, so cords and stands that leave the
    body still read on the Dusk surface. At 24 px and below (lists, menus) a
    device is its Symbol in the theme's text-primary, like any list glyph.
    """
    if size <= TINY:
        return status(sym or glyph, "text-primary", theme, size, title, mirror)
    scale = 4.6 if size > SMALL else 5.0
    stroke = (1.15 if size > SMALL else 1.6) * 2.6 / scale * 1.4
    transform = f"translate({64 - 12 * scale:.2f} {64 - 12 * scale:.2f}) scale({scale})" + (MIRROR if mirror else "")
    art = pick(glyph, size)
    bodies = "".join(f'<path d="{d}"/>' for d in art.fill)
    lines = "".join(f'<path d="{d}"/>' for d in art.line)
    dots = "".join(f'<path d="{d}"/>' for d in art.dot)
    body = (
        f'<g transform="{transform}" {CAPS} stroke-width="{stroke:.3g}">'
        '<g transform="translate(0 0.6)" fill="#000000" fill-opacity="0.22" stroke="none" filter="url(#ds)">'
        f"{bodies}</g>"
        f'<g fill="url(#metal)" stroke="{DEVICE_EDGE}">{bodies}</g>'
        f'<g fill="none" stroke="#FFFFFF" stroke-opacity="0.5" stroke-width="{stroke * 1.9:.3g}">{lines}</g>'
        f'<g fill="none" stroke="{DEVICE_INK}">{lines}</g>'
        f'<g fill="{DEVICE_INK}" stroke="none">{dots}</g></g>'
    )
    defs = (
        _gradient("metal", DEVICE_BODY)
        + '<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="0.55"/></filter>'
    )
    return _doc(size, title, defs, body)


def emblem(glyph: Glyph, colour: str, title: str, size: int = 128, theme: str = "light") -> str:
    """A file-corner emblem: a filled circle with a white rim and a white glyph.

    Drawn to survive 16 px: the disc fills the canvas, the glyph is heavy.
    """
    fill = palette.mark_colour(colour, theme)
    stroke = 2.4 if size > SMALL else 2.9
    style = Style("#FFFFFF", stroke, glaze=0, shadow=False)
    body = (
        '<circle cx="64" cy="66" r="58" fill="#000000" fill-opacity="0.18" filter="url(#drop)"/>'
        f'<circle cx="64" cy="64" r="56" fill="{fill}" stroke="#FFFFFF" stroke-width="8"/>'
        + _glyph_group(pick(glyph, size), style, "translate(30.4 30.4) scale(2.8)", False)
    )
    return _doc(size, title, DROP, body)
