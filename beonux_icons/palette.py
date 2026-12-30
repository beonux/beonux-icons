"""Colour values, copied from the beonux Design System `tokens.json`.

Only the `PROPOSED` entries are new: they fill the two hue gaps the
Iconography section names (yellow-green ~95, purple ~290) and the folder
colours for each accent preset. They must be recorded in `tokens.json`
before release (docs/DESIGN-DELTA.md lists them).
"""

from __future__ import annotations

import math

# Ceramic hue map: Iconography section, "Hue map" table. Owner decision
# 2026-12-19 (docs/HIG-AUDIT.md 4.2): the glyph holds 3:1 across every tile,
# so amber and lime take the dark ink and green and teal are deepened in
# OKLCH lightness (-0.03, -0.06) until white reaches 3:1 at the top.
CERAMIC = {
    "terminal": ("#2A303C", "#12151C", "#FFFFFF"),
    "settings": ("#E9ECF1", "#B9C0CB", "#2A303C"),
    "hardware": ("#6B7686", "#434C5A", "#FFFFFF"),
    "apps": ("#F2694B", "#C23A22", "#FFFFFF"),
    "power": ("#F5B23A", "#C98410", "#2A303C"),
    "security": ("#1CA971", "#007146", "#FFFFFF"),
    "updates": ("#00A2B1", "#006D7A", "#FFFFFF"),
    "files": ("#3A8DF5", "#1A5CC2", "#FFFFFF"),
    "editor": ("#7A68F0", "#4C37C0", "#FFFFFF"),
    "dotfiles": ("#D2558C", "#962A5A", "#FFFFFF"),
    # PROPOSED: the two widest free gaps named by the Iconography section.
    "lime": ("#86C23F", "#4E8A16", "#2A303C"),
    "purple": ("#B266E6", "#7632B0", "#FFFFFF"),
}

# Semantic hue families: icon catalogues pick one of these names.
HUE = {
    "neutral-dark": "terminal",
    "neutral-light": "settings",
    "neutral-mid": "hardware",
    "coral": "apps",
    "amber": "power",
    "green": "security",
    "teal": "updates",
    "blue": "files",
    "violet": "editor",
    "magenta": "dotfiles",
    "lime": "lime",
    "purple": "purple",
}

FOLDER = {"front_top": "#5BA4FF", "front_bottom": "#2E78E6", "back": "#1B58B5"}
FOLDER_BACK_TOP = "#2F7BE0"  # the shipped folder asset's back gradient top
FOLDER_GLYPH = "#0E3F86"  # deep blue, drawn at 55%

ACCENT_PRESETS = {
    "indigo": "#6E73E0",
    "blue": "#3F86E8",
    "slate": "#6A7896",
    "rose": "#C95A86",
    "coral": "#E06A4E",
    "gilt": "#C9A04E",
    "green": "#3FA87A",
    "graphite": "#8E8C96",
}

# Dusk (dark) and Porcelain (light) values used by full-colour status art
# and by Mono mode.
THEMES = {
    "dark": {
        "text-primary": "#F1F0F8",
        "accent": "#ACB2FF",
        "status-ok": "#5AD08F",
        "status-warn": "#F2B451",
        "status-critical": "#FF7A6B",
        "surface-card": "#16172A",
        "control-off": ("#A8ACE6", 0.14),
    },
    "light": {
        "text-primary": "#2A2320",
        "accent": "#4A4EB0",
        "status-ok": "#1E7442",
        "status-warn": "#935600",
        "status-critical": "#B8261C",
        "surface-card": "#FBF8F3",
        "control-off": ("#4A3A2E", 0.09),
    },
}


# (line, edge) of an icon that is one file in both themes: Porcelain's accent on
# Dusk's text colour (docs/DESIGN-DELTA.md, "One drawing for both themes").
EDGED = (THEMES["light"]["accent"], THEMES["dark"]["text-primary"])


def _hex_to_rgb(value: str) -> tuple[float, float, float]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]


def _rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{round(min(1, max(0, c)) * 255):02X}" for c in rgb)


SRGB_KNEE = 0.04045
LINEAR_KNEE = 0.0031308


def _lin(c: float) -> float:
    return c / 12.92 if c <= SRGB_KNEE else ((c + 0.055) / 1.055) ** 2.4


def _gam(c: float) -> float:
    return 12.92 * c if c <= LINEAR_KNEE else 1.055 * c ** (1 / 2.4) - 0.055


def to_oklch(value: str) -> tuple[float, float, float]:
    """Hex colour to OKLCH (lightness, chroma, hue in degrees)."""
    r, g, b = (_lin(c) for c in _hex_to_rgb(value))
    lc = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    mc = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    sc = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    ok_l = 0.2104542553 * lc + 0.7936177850 * mc - 0.0040720468 * sc
    ok_a = 1.9779984951 * lc - 2.4285922050 * mc + 0.4505937099 * sc
    ok_b = 0.0259040371 * lc + 0.7827717662 * mc - 0.8086757660 * sc
    return ok_l, math.hypot(ok_a, ok_b), math.degrees(math.atan2(ok_b, ok_a)) % 360


def from_oklch(ok_l: float, chroma: float, hue: float) -> str:
    """OKLCH to a clipped hex colour."""
    ok_a = chroma * math.cos(math.radians(hue))
    ok_b = chroma * math.sin(math.radians(hue))
    lc = (ok_l + 0.3963377774 * ok_a + 0.2158037573 * ok_b) ** 3
    mc = (ok_l - 0.1055613458 * ok_a - 0.0638541728 * ok_b) ** 3
    sc = (ok_l - 0.0894841775 * ok_a - 1.2914855480 * ok_b) ** 3
    r = 4.0767416621 * lc - 3.3077115913 * mc + 0.2309699292 * sc
    g = -1.2684380046 * lc + 2.6097574011 * mc - 0.3413193965 * sc
    b = -0.0041960863 * lc - 0.7034186147 * mc + 1.7076147010 * sc
    return _rgb_to_hex((_gam(r), _gam(g), _gam(b)))


def shift_like(base: str, reference: str, target: str) -> str:
    """Move `base` the way `reference` would move to become `target`.

    Lightness offsets are kept, hue rotates to the target, and chroma
    scales by the target/reference ratio, so a preset folder keeps the
    exact light-to-dark relationship of the canonical folder blues.
    """
    bl, bc, bh = to_oklch(base)
    rl, rc, rh = to_oklch(reference)
    tl, tc, th = to_oklch(target)
    ratio = tc / rc if rc else 1.0
    return from_oklch(bl + (tl - rl) * 0.5, bc * ratio, (bh + th - rh) % 360)


def folder_colours(preset: str | None) -> dict[str, str]:
    """Folder colours for the default blues or for an accent preset."""
    canon = dict(FOLDER, back_top=FOLDER_BACK_TOP, glyph=FOLDER_GLYPH)
    if preset is None:
        return canon
    ref, tgt = ACCENT_PRESETS["blue"], ACCENT_PRESETS[preset]
    return {k: shift_like(v, ref, tgt) for k, v in canon.items()}


def composite(rgb: str, alpha: float, ground: str) -> str:
    """`rgb` at `alpha` over an opaque `ground`."""
    fg, bg = _hex_to_rgb(rgb), _hex_to_rgb(ground)
    return _rgb_to_hex(tuple(alpha * f + (1 - alpha) * b for f, b in zip(fg, bg, strict=True)))  # type: ignore[arg-type]


def luminance(value: str) -> float:
    """WCAG relative luminance."""
    r, g, b = (_lin(c) for c in _hex_to_rgb(value))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    """WCAG contrast ratio."""
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def ink_on(colour: str, ground: str, ratio: float) -> str:
    """`colour`, darkened in OKLCH (same hue) until it reaches `ratio` on `ground`."""
    ok_l, chroma, hue = to_oklch(colour)
    ink = colour
    while contrast(ink, ground) < ratio and ok_l > 0:
        ok_l -= 0.01
        ink = from_oklch(ok_l, chroma, hue)
    return ink


# PROPOSED dark-theme overrides (beonux-dark): the light-silver tile gets a
# deeper bottom edge so it does not glow on Dusk; paper is dimmed so file
# icons do not glare; folders lose a little lightness.
CERAMIC_DARK = {"settings": ("#DDE1E8", "#9AA2AF", "#2A303C")}
PAPER = {"light": ("#FFFFFF", "#E9ECF1"), "dark": ("#E4E7EC", "#C9CED7")}
FOLDER_DARK_SHIFT = -0.035  # OKLCH lightness


def ceramic(hue: str, theme: str = "light") -> tuple[str, str, str]:
    """(top, bottom, ink) of a hue family in a theme."""
    key = HUE.get(hue, hue)
    if theme == "dark" and key in CERAMIC_DARK:
        return CERAMIC_DARK[key]
    return CERAMIC[key]


# PROPOSED (Dusk): a tile whose base reads below this against the Dusk card
# loses its outline there, because its drop shadow and dark lower rim
# vanish on a dark surface. Such a tile gets a light rim all round instead.
SILHOUETTE = 1.5


def light_rim(base: str, theme: str) -> bool:
    """Whether a tile with this base colour needs the light rim in `theme`."""
    return theme == "dark" and contrast(base, THEMES["dark"]["surface-card"]) < SILHOUETTE


def darker(colour: str, amount: float) -> str:
    """`colour` with OKLCH lightness moved by `amount` (negative = darker)."""
    ok_l, chroma, hue = to_oklch(colour)
    return from_oklch(max(0.0, ok_l + amount), chroma, hue)


def folder_colours_for(preset: str | None, theme: str) -> dict[str, str]:
    """Folder colours, tuned down a step for the Dusk theme."""
    base = folder_colours(preset)
    if theme != "dark":
        return base
    return {k: darker(v, FOLDER_DARK_SHIFT) for k, v in base.items()}


STATUS_CLASS = {"status-critical": "error", "status-warn": "warning", "status-ok": "success"}


def mark_colour(key: str, theme: str) -> str:
    """Fill of an emblem: a status token, or a hue family's deep tone.

    An emblem carries its own white rim and white glyph, so its fill is judged
    against white, never against the theme's surface: status tokens take their
    Porcelain values in both themes (the Dusk values are light, made for dark
    grounds, and would fail under a white glyph).
    """
    if key.startswith("#"):
        return key
    if key in THEMES["light"]:
        return THEMES["light"][key]
    return CERAMIC[HUE.get(key, key)][1]


BADGE_STEP = 0.01  # OKLCH lightness per darkening step
BADGE_MIN_CONTRAST = 3.0  # Design System minimum for glyphs


def badge(hue: str) -> tuple[str, str, str]:
    """(top, bottom, ink) of a Settings badge.

    Badges are flat and small (about 28 px), so a white glyph must reach
    3:1 on the badge's lightest stop. White-ink hues are walked down in
    OKLCH lightness, both stops together, until it does: same hue, deeper
    glaze. Dark-ink hues (silver, amber, lime) are left as they are.
    """
    top, bottom, ink = ceramic(hue)
    if ink.upper() != "#FFFFFF":
        return top, bottom, ink
    shift = 0.0
    while contrast(ink, darker(top, shift)) < BADGE_MIN_CONTRAST and shift > -0.5:  # noqa: PLR2004 - floor on the walk
        shift -= BADGE_STEP
    return darker(top, shift), darker(bottom, shift), ink


ACCENT_MIN_CONTRAST = 4.5  # accent as text, glyph and link (Design System)


def ink_off(colour: str, ground: str, ratio: float) -> str:
    """`colour`, lightened in OKLCH (same hue) until it reaches `ratio` on a dark `ground`."""
    ok_l, chroma, hue = to_oklch(colour)
    ink = colour
    while contrast(ink, ground) < ratio and ok_l < 1:
        ok_l += 0.01
        ink = from_oklch(ok_l, chroma, hue)
    return ink


def accent_for(preset: str | None, theme: str) -> str:
    """The `accent` token for an accent preset in a theme.

    The default (Indigo) is the Design System's own value. Other presets
    keep its OKLCH lightness and chroma, take the preset's hue, and are then
    walked to 4.5:1 on `surface-card`: darker on Porcelain, lighter in Dusk.
    """
    base = THEMES[theme]["accent"]
    if preset in {None, "indigo"}:
        return base
    ok_l, chroma, _ = to_oklch(base)
    _, preset_chroma, hue = to_oklch(ACCENT_PRESETS[preset])
    chroma = min(chroma, preset_chroma * 1.1)  # graphite and slate stay quiet
    colour = from_oklch(ok_l, chroma, hue)
    ground = THEMES[theme]["surface-card"]
    walk = ink_on if theme == "light" else ink_off
    return walk(colour, ground, ACCENT_MIN_CONTRAST)


# Starred: amber, never the accent (a star is a mark the user set, not a
# state of the interface). Porcelain takes ceramic-power-bottom walked to 3:1
# on the card; Dusk takes ceramic-power-top as it is.
for _theme, _star in (
    ("light", ink_on(CERAMIC["power"][1], THEMES["light"]["surface-card"], 3.0)),
    ("dark", CERAMIC["power"][0]),
):
    THEMES[_theme]["star"] = _star
