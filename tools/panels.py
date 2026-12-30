"""The launcher and the control centre, drawn as the Design Guidelines 0.0.4 specify them.

Launcher: 640 px panel on glass-elevated, radius-panel 24, its top at 28% of
the display; an 18 px field; rows 44 px tall with 28 px icons; an empty field
shows the eight most-used apps as 56 px Ceramic icons. Control centre: 310 px
panel dropping from the status Symbol, tiles in two columns (radius-tile 12,
gap 10, 18 px Symbols) and full-width sliders. `progress` is the open spring,
0 closed and 1 open.
"""

from __future__ import annotations

from tools.shell import BAR_H, BAR_Y, GAP, STATUS_X, H, Paint, W, centred, glass, shadow, text

LAUNCHER_W = 640
LAUNCHER_Y = round(H * 0.28)
GRID = [
    ("yazi", "Files"),
    ("kitty", "Terminal"),
    ("helix", "Editor"),
    ("beonux-ctl", "Settings"),
    ("beonux-apps", "Apps"),
    ("beonux-updates", "Updates"),
    ("beonux-security", "Security"),
    ("calendar", "Calendar"),
]
# What "fi" finds, in the guide's order: apps, settings, then files and folders.
RESULTS = {
    "f": [("app", "yazi", "Files", "App"), ("app", "preferences-system-firewall", "Firewall", "Settings")],
    "fi": [
        ("app", "yazi", "Files", "App"),
        ("app", "preferences-system-firewall", "Firewall", "Settings"),
        ("places", "folder", "fixtures", "Folder"),
        ("mimetypes", "application-pdf", "final-report.pdf", "File"),
    ],
}
CC_W = 310
TILES = [
    ("status", "network-wireless-signal-excellent", "Wi-Fi", "Studio-5G", True),
    ("status", "bluetooth-active", "Bluetooth", "Headphones", True),
    ("status", "power-profile-balanced", "Power Mode", "Balanced", False),
    ("status", "do-not-disturb", "Do Not Disturb", "Off", False),
    ("status", "weather-clear-night", "Dark", "On", True),
    ("actions", "media-record", "Screen Recording", "Off", False),
]
DARK_TILE = 4


def _open(progress: float, box: tuple[float, float, float, float], body: str) -> str:
    """Scale from 0.96 about the panel's top centre and fade in, as the launcher spring does."""
    x, y, w, _ = box
    s = 0.96 + 0.04 * progress
    ox, oy = x + w / 2, y
    alpha = max(0.0, min(1.0, progress / 0.6))
    return f'<g opacity="{alpha:.3f}" transform="translate({ox} {oy}) scale({s:.4f}) translate({-ox} {-oy})">{body}</g>'


def _field(p: Paint, x: float, y: float, query: str) -> str:
    t = p.tokens
    caret_x = x + 52 + len(query) * 10.2
    return (
        p.symbol("actions", "system-search", (x + 22, y + 21), 18)
        + text((x + 52, y + 36), query or "Search", t["ink"] if query else t["muted"], 18)
        + f'<rect x="{caret_x + 2}" y="{y + 20}" width="1.5" height="21" fill="{t["accent"]}"/>'
    )


def _grid(p: Paint, x: float, y: float) -> str:
    parts = []
    for i, (name, label) in enumerate(GRID):
        cx = x + 40 + (i % 4) * 140 + 70
        cy = y + 76 + (i // 4) * 104
        parts.append(p.app(name, (cx - 28, cy), 56))
        parts.append(centred((cx, cy + 74), label, p.tokens["ink"], 12.5))
    return "".join(parts)


def _results(p: Paint, x: float, y: float, rows: list[tuple[str, str, str, str]]) -> str:
    t, parts = p.tokens, []
    for i, (ctx, name, label, kind) in enumerate(rows):
        top = y + 68 + i * 48
        if i == 0:
            parts.append(
                f'<rect x="{x + 12}" y="{top}" width="{LAUNCHER_W - 24}" height="44" rx="12" '
                f'fill="{t["control-hover"]}"/>'
            )
            parts.append(text((x + LAUNCHER_W - 64, top + 27), "Enter", t["muted"], 11.5))
        size = "scalable" if ctx == "app" else "32"
        folder = "apps" if ctx == "app" else ctx
        parts.append(p.place((size, folder, name), (x + 24, top + 8), 28))
        parts.append(text((x + 64, top + 20), label, t["ink"], 13.5, 500))
        parts.append(text((x + 64, top + 35), kind, t["muted"], 11.5))
    return "".join(parts)


def launcher(p: Paint, progress: float, query: str) -> str:
    """The launcher, centred, with the grid of most-used apps or the results for `query`."""
    if progress <= 0:
        return ""
    x, y, h = (W - LAUNCHER_W) / 2, LAUNCHER_Y, 300
    fid = p.uid("sh")
    body = (
        shadow(p, fid, 22, 54)
        + f'<rect x="{x}" y="{y}" width="{LAUNCHER_W}" height="{h}" rx="24" fill="#000" opacity="0.5" '
        f'filter="url(#{fid})"/>'
        + glass(p, (x, y, LAUNCHER_W, h), 24, "glass-elevated", 28)
        + _field(p, x, y, query)
        + f'<path d="M{x + 16} {y + 58}H{x + LAUNCHER_W - 16}" stroke="{p.tokens["border"]}"/>'
        + (_results(p, x, y, RESULTS.get(query, [])) if query else _grid(p, x, y))
    )
    return _open(progress, (x, y, LAUNCHER_W, h), body)


def cc_origin() -> tuple[float, float]:
    """Top left of the control centre, under the status Symbol that opens it."""
    return min(W - GAP - CC_W, STATUS_X - 40), BAR_Y + BAR_H + 8


def dark_tile_centre() -> tuple[float, float]:
    """Where the pointer clicks the Dark tile."""
    x, y = cc_origin()
    col, row = DARK_TILE % 2, DARK_TILE // 2
    return x + 12 + col * 148 + 40, y + 12 + row * 70 + 28


def _tile(p: Paint, i: int, origin: tuple[float, float], on: bool) -> str:
    ctx, symbol, label, state, _ = TILES[i]
    x = origin[0] + 12 + (i % 2) * 148
    y = origin[1] + 12 + (i // 2) * 70
    t = p.tokens
    fill = t["accent"] if on else t["control-off"]
    ink = t["on-accent"] if on else t["ink"]
    sub = "rgba(255,255,255,0.82)" if on else t["muted"]
    sym = p.symbol(ctx, symbol, (x + 12, y + 12), 18)
    if on:
        sym = sym.replace(t["ink"], "#FFFFFF")
    return (
        f'<rect x="{x}" y="{y}" width="138" height="60" rx="12" fill="{fill}"/>'
        + sym
        + text((x + 12, y + 44), label, ink, 12.5, 600)
        + text((x + 12, y + 56), state if i != DARK_TILE else ("On" if on else "Off"), sub, 10.5)
    )


def _slider(p: Paint, x: float, y: float, symbol: str, level: float) -> str:
    t = p.tokens
    track = CC_W - 24 - 32
    return (
        p.symbol("status", symbol, (x, y - 8), 16)
        + f'<rect x="{x + 28}" y="{y - 3}" width="{track}" height="6" rx="3" fill="{t["control-off"]}"/>'
        + f'<rect x="{x + 28}" y="{y - 3}" width="{track * level}" height="6" rx="3" fill="{t["accent"]}"/>'
    )


def control_centre(p: Paint, progress: float, dark_on: bool) -> str:
    """The control centre: six tiles, then Brightness and Volume."""
    if progress <= 0:
        return ""
    x, y = cc_origin()
    h = 12 + 3 * 70 + 64
    fid = p.uid("sh")
    tiles = "".join(_tile(p, i, (x, y), dark_on if i == DARK_TILE else TILES[i][4]) for i in range(len(TILES)))
    body = (
        shadow(p, fid, 22, 54)
        + f'<rect x="{x}" y="{y}" width="{CC_W}" height="{h}" rx="24" fill="#000" opacity="0.5" filter="url(#{fid})"/>'
        + glass(p, (x, y, CC_W, h), 24, "glass-elevated", 28)
        + tiles
        + _slider(p, x + 14, y + 12 + 3 * 70 + 16, "display-brightness", 0.72)
        + _slider(p, x + 14, y + 12 + 3 * 70 + 44, "audio-volume-high", 0.45)
    )
    return _open(progress, (x, y, CC_W, h), body)
