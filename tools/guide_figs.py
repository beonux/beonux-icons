"""The guideline figures, one function each. Every icon is a real build."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager

from beonux_icons import fit, palette, render
from beonux_icons.catalog.spec import Icon

from .guide_draw import DARK, LIGHT, Style, alpha, document, find, icon_svg, line, nest, panel, pixel_view, text

Item = tuple[Icon, str]  # an icon and its label ("" for none)
Band = tuple[float, float, float]  # x, y and width of a row of icons
ACCENT = "#4A4EB0"
CORE = ("kitty", "beonux-ctl", "beonux-security", "beonux-updates", "beonux-apps", "beonux-hardware")
FULL = 128  # icons drawn larger than SMALL use the 128 px master
SMALL = 32
# Panels of the 1600 x 900 canvas: top half, bottom half, whole.
TOP, BOTTOM, WHOLE = (40, 40, 1520, 390), (40, 470, 1520, 390), (40, 40, 1520, 820)


def _apps(*names: str) -> list[Item]:
    return [(find("apps", n), find("apps", n).title) for n in names]


def _master(size: float) -> int:
    return FULL if size > SMALL else int(size)


def _row(items: Sequence[Item], band: Band, size: float, variant: str, colours: tuple) -> str:
    """Icons centred in a band, with their labels under them."""
    x0, y, w = band
    gap = min(size * 0.6, (w - len(items) * size) / (len(items) + 1))
    x = x0 + (w - len(items) * size - (len(items) - 1) * gap) / 2
    out = []
    for i, (icon, label) in enumerate(items):
        px = x + i * (size + gap)
        out.append(nest(icon_svg(icon, _master(size), variant), f"{variant}{y:g}-{i}-", (px, y), size))
        if label:
            out.append(text(label, (px + size / 2, y + size + 34), Style(colours[3], 19)))
    return "".join(out)


def overview() -> str:
    """Ceramic in Porcelain and Dusk."""
    first = [(i, "") for i, _ in _apps(*CORE[:4])]
    second = [(i, "") for i, _ in _apps("accessories-calculator", "calendar", "accessories-camera", "archive-manager")]
    body = panel((40, 40, 740, 820), LIGHT[1]) + panel((820, 40, 740, 820), DARK[1])
    for x0, v, c in ((40, "Beonux", LIGHT), (820, "Beonux-Dark", DARK)):
        body += _row(first, (x0, 250, 740), 140, v, c) + _row(second, (x0, 510, 740), 140, v, c)
    return document(body, LIGHT[0])


CALLOUTS = (  # label, point on the 128 tile; ordered top to bottom so no leader crosses another
    ("Rim: light above, dark below", (90, 11)),
    ("Sheen", (44, 26)),
    ("Glyph: 2.6x, 1.65 stroke", (78, 46)),
    ("Glaze: 18% fill of a closed shape", (72, 72)),
    ("Superellipse tile, n = 5", (118, 96)),
    ("Contact shadow", (96, 121)),
)


def app_icon_anatomy() -> str:
    """The layers of a Ceramic tile, called out."""
    scale, x0, y0 = 5.6, 110, 90
    body = panel(WHOLE, LIGHT[1]) + nest(icon_svg(find("apps", "beonux-security"), FULL), "a-", (x0, y0), FULL * scale)
    for i, (label, (px, py)) in enumerate(CALLOUTS):
        ty, at = 150 + i * 120, (x0 + px * scale, y0 + py * scale)
        body += line(at, (960, ty - 7), LIGHT[3]) + f'<circle cx="{at[0]:g}" cy="{at[1]:g}" r="6" fill="{ACCENT}"/>'
        body += text(label, (980, ty), Style(LIGHT[2], 26, 600, "start"))
    return document(body, LIGHT[0])


def app_icon_sizes() -> str:
    """One tile at every size the theme ships, drawn at its true size."""
    icon = find("apps", "kitty")
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, DARK[1])
    for y0, v, c in ((40, "Beonux", LIGHT), (470, "Beonux-Dark", DARK)):
        x = 170
        for s in (128, 64, 48, 32, 24, 16):
            body += nest(icon_svg(icon, _master(s), v), f"s{v}{s}-", (x, y0 + 250 - s), s)
            body += text(f"{s} px", (x + s / 2, y0 + 310), Style(c[3]))
            x += s + 150
    return document(body, LIGHT[0])


KEYLINES = (  # label, keyline path on the 24 grid, (context, name) drawn over it
    ("Circle 20", "M2 12A10 10 0 1 0 22 12A10 10 0 1 0 2 12Z", ("status", "user-available")),
    ("Square 18", "M3 3H21V21H3Z", ("actions", "window-maximize")),
    ("Portrait 16 x 20", "M4 2H20V22H4Z", ("mimetypes", "text-x-generic")),
    ("Landscape 20 x 16", "M2 4H22V20H2Z", ("devices", "battery")),
)


def _grid(x: float, y: float, unit: float) -> str:
    return "".join(
        line((x + k * unit, y), (x + k * unit, y + 24 * unit), "#D9D2C7", 1)
        + line((x, y + k * unit), (x + 24 * unit, y + k * unit), "#D9D2C7", 1)
        for k in range(25)
    )


def _keyline(d: str, x: float, y: float, unit: float) -> str:
    return (
        f'<path d="{d}" transform="translate({x:g} {y:g}) scale({unit})" fill="none" '
        f'stroke="{ACCENT}" stroke-width="{2 / unit:.3f}" stroke-dasharray="{6 / unit:.3f} {4 / unit:.3f}"/>'
    )


def symbol_keylines() -> str:
    """The four keylines of the 24-unit grid, each with a Symbol drawn on it."""
    unit, body = 13, panel(WHOLE, LIGHT[1])
    for i, (label, keyline, (ctx, name)) in enumerate(KEYLINES):
        x, y = 95 + i * 370, 255
        art = render.symbolic(find(ctx, name).symbolic_glyph, 48, name).replace("currentColor", LIGHT[2])
        body += f'<rect x="{x:g}" y="{y:g}" width="{24 * unit}" height="{24 * unit}" fill="#FFFFFF"/>'
        body += _grid(x, y, unit) + _keyline(keyline, x, y, unit) + nest(art, f"k{i}-", (x, y), 24 * unit)
        body += text(label, (x + 12 * unit, y + 24 * unit + 60), Style(LIGHT[2], 24, 600))
    return document(body, LIGHT[0])


@contextmanager
def _unfitted() -> Iterator[None]:
    saved, fit.FITTED = fit.FITTED, ()
    try:
        yield
    finally:
        fit.FITTED = saved


FIT_SAMPLES = (
    ("actions", "list-remove"),
    ("actions", "go-next"),
    ("status", "dialog-warning"),
    ("places", "user-home"),
)
FIT_ROWS = (("Scaled from the 24-unit drawing", False), ("Fitted to the pixel grid", True))


def _at_16(ctx: str, name: str, fitted: bool) -> str:
    glyph = find(ctx, name).symbolic_glyph
    if fitted:
        return render.symbolic(glyph, 16, name)
    with _unfitted():
        return render.symbolic(glyph, 16, name)


def symbol_pixel_fitting() -> str:
    """The same Symbols at 16 px before and after pixel fitting."""
    body = panel(WHOLE, LIGHT[1])
    for r, (label, fitted) in enumerate(FIT_ROWS):
        y = 110 + r * 390
        body += text(label, (100, y), Style(LIGHT[2], 26, 600, "start"))
        for i, (ctx, name) in enumerate(FIT_SAMPLES):
            cover = alpha(_at_16(ctx, name, fitted), 16)
            body += pixel_view(cover, (100 + i * 360, y + 40), 13, LIGHT[2], "#E4DDD2")
    return document(body, LIGHT[0])


WEIGHT_SAMPLES = (
    ("actions", "edit-copy"),
    ("places", "user-home"),
    ("actions", "system-search"),
    ("status", "user-available"),
)


def symbol_sizes() -> str:
    """Symbols at 16, 24, 32 and 48 px on Porcelain and Dusk."""
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, DARK[1])
    for y0, c in ((40, LIGHT), (470, DARK)):
        for j, s in enumerate((16, 24, 32, 48)):
            x = 160 + j * 360
            for i, (ctx, name) in enumerate(WEIGHT_SAMPLES):
                art = render.symbolic(find(ctx, name).symbolic_glyph, s, name).replace("currentColor", c[2])
                body += nest(art, f"w{y0}{s}{i}-", (x + i * (s + 18), y0 + 200 - s / 2), s)
            body += text(f"{s} px", (x + 2 * (s + 18) - 9, y0 + 320), Style(c[3]))
    return document(body, LIGHT[0])


HUE_SAMPLES = (
    ("neutral-dark", "kitty"),
    ("neutral-light", "beonux-ctl"),
    ("neutral-mid", "beonux-hardware"),
    ("coral", "beonux-apps"),
    ("amber", "calendar"),
    ("green", "beonux-security"),
    ("teal", "beonux-updates"),
    ("blue", "archive-manager"),
    ("violet", "accessories-text-editor"),
    ("magenta", "accessories-painting"),
    ("lime", "accessories-calculator"),
    ("purple", "accessories-podcast"),
)


def color() -> str:
    """The twelve hue families, each on a tile that uses it."""
    body = panel(WHOLE, LIGHT[1])
    for i, (hue, name) in enumerate(HUE_SAMPLES):
        x, y = 105 + (i % 6) * 240, 110 + (i // 6) * 390
        top, bottom, _ = palette.ceramic(hue)
        body += nest(icon_svg(find("apps", name), FULL), f"h{i}-", (x, y), 170)
        body += text(hue, (x + 85, y + 225), Style(LIGHT[2], 22, 600))
        body += text(f"{top}  {bottom}", (x + 85, y + 258), Style(LIGHT[3], 17))
    return document(body, LIGHT[0])
