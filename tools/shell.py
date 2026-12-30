"""The beonux shell drawn as SVG from the Design Guidelines' tokens, for the README demo.

Every surface takes its measurements from the Design Guidelines 0.0.4
(Components: Bar, Dock, Control centre, Launcher, Windows) and its colours from
the Color tokens, in Dusk (`dark`) and Porcelain (`light`). The icons are the
built theme files, placed with `tools.context.Icons`. `tools.demo` composes a
frame from these parts; `tools.apps` draws what is inside the windows.
"""

from __future__ import annotations

from dataclasses import dataclass

from beonux_icons import render
from tools.context import FONT, Icons, _text

W, H = 1280, 720  # one logical display, 1280 x 720
GAP = 12  # space-3: window gaps, bar and dock insets
BAR_Y, BAR_H = 12, 32
DOCK_ICON, DOCK_PAD = 44, 8
DOCK_H = DOCK_ICON + 2 * DOCK_PAD
DOCK_Y = H - GAP - DOCK_H
TOP = BAR_Y + BAR_H + GAP  # windows sit below the bar
BOTTOM = DOCK_Y - GAP  # and above the dock

# Color tokens, Dusk and Porcelain (Design Guidelines 0.0.4, Color).
TOKENS = {
    "dark": {
        "page": "#0D0D18",
        "card": "#16172A",
        "raised": "#1F2036",
        "ink": "#F1F0F8",
        "muted": "#A6A6C2",
        "accent": "#5357C6",
        "on-accent": "#FFFFFF",
        "focus": "rgba(172,178,255,0.60)",
        "glass-panel": "rgba(22,21,35,0.70)",
        "glass-elevated": "rgba(30,32,54,0.78)",
        "glass-dock": "rgba(20,19,32,0.62)",
        "rim": "rgba(168,172,230,0.16)",
        "rim-light": "rgba(169,174,234,0.45)",
        "border": "rgba(168,172,230,0.12)",
        "control-off": "rgba(168,172,230,0.14)",
        "control-hover": "rgba(168,172,230,0.22)",
        "shadow": "#05050C",
        "shadow-alpha": 0.45,
    },
    "light": {
        "page": "#F2ECE3",
        "card": "#FBF8F3",
        "raised": "#FFFFFF",
        "ink": "#2A2320",
        "muted": "#695C53",
        "accent": "#4A4EB0",
        "on-accent": "#FFFFFF",
        "focus": "rgba(74,78,176,0.55)",
        "glass-panel": "rgba(250,246,240,0.72)",
        "glass-elevated": "rgba(253,251,247,0.84)",
        "glass-dock": "rgba(246,240,231,0.66)",
        "rim": "rgba(74,58,46,0.12)",
        "rim-light": "rgba(255,251,244,0.95)",
        "border": "rgba(74,58,46,0.12)",
        "control-off": "rgba(74,58,46,0.09)",
        "control-hover": "rgba(74,58,46,0.14)",
        "shadow": "#4A3A2E",
        "shadow-alpha": 0.15,
    },
}
DOCK = [
    ("yazi", "Files"),
    ("kitty", "Terminal"),
    ("helix", "Editor"),
    ("beonux-apps", "Apps"),
    ("beonux-ctl", "Settings"),
    ("beonux-updates", "Updates"),
    ("beonux-security", "Security"),
    ("calendar", "Calendar"),
]
BAR = [
    ("status", "network-wireless-signal-excellent"),
    ("status", "bluetooth-active"),
    ("status", "audio-volume-high"),
    ("status", "battery-level-80"),
]
STATUS_X = W - GAP - 112 - len(BAR) * 26  # the Symbol the control centre drops from


@dataclass
class Paint:
    """What every part needs: the icons, the theme's tokens and a counter for unique ids."""

    icons: Icons
    theme: str
    n: int = 0

    @property
    def tokens(self) -> dict:
        """The theme's tokens."""
        return TOKENS[self.theme]

    def uid(self, stem: str) -> str:
        """A fresh element id."""
        self.n += 1
        return f"{stem}{self.n}"

    def place(self, ref: tuple[str, str, str], at: tuple[float, float], px: int) -> str:
        """A built icon (size folder, context, name); a missing one is an error, never a gap."""
        svg = self.icons.place(ref, at, px)
        if not svg:
            raise FileNotFoundError(f"no built icon {'/'.join(ref)}")
        return svg

    def symbol(self, ctx: str, name: str, at: tuple[float, float], px: int) -> str:
        """A Symbol, inked by the icon loader."""
        return self.place(("symbolic", ctx, f"{name}-symbolic"), at, px)

    def app(self, name: str, at: tuple[float, float], px: int) -> str:
        """A Ceramic app icon from the scalable master."""
        return self.place(("scalable", "apps", name), at, px)


def text(at: tuple[float, float], s: str, colour: str, size: float = 13.5, weight: int = 400) -> str:
    """Interface text in Inter."""
    return _text(at, s, colour, size, weight)


def centred(at: tuple[float, float], s: str, colour: str, size: float = 12, weight: int = 400) -> str:
    """Interface text centred on `at`."""
    x, y = at
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{size}" '
        f'font-weight="{weight}" fill="{colour}">{render.esc(s)}</text>'
    )


def shadow(p: Paint, fid: str, dy: float, blur: float) -> str:
    """A drop-shadow filter in the theme's shadow colour (shadow-window, -panel, -dock)."""
    t = p.tokens
    return (
        f'<filter id="{fid}" x="-20%" y="-20%" width="140%" height="150%">'
        f'<feDropShadow dx="0" dy="{dy}" stdDeviation="{blur / 2}" flood-color="{t["shadow"]}" '
        f'flood-opacity="{t["shadow-alpha"]}"/></filter>'
    )


def glass(p: Paint, box: tuple[float, float, float, float], radius: float, fill: str, blur: float) -> str:
    """Glass: the world behind, blurred and clipped, then the tint, the rim and the top light."""
    x, y, w, h = box
    clip, fid = p.uid("clip"), p.uid("blur")
    return (
        f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}"/></clipPath>'
        f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="{blur / 2}"/>'
        "</filter>"
        f'<g clip-path="url(#{clip})"><use href="#world" filter="url(#{fid})"/></g>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{p.tokens[fill]}" '
        f'stroke="{p.tokens["rim"]}"/>'
        f'<path d="M{x + radius} {y + 0.5}H{x + w - radius}" stroke="{p.tokens["rim-light"]}" stroke-width="1"/>'
    )


def bar(p: Paint, workspace: int, clock: str) -> str:
    """The bar: start-here, workspaces, status Symbols and the clock on glass-panel."""
    t = p.tokens
    parts = [glass(p, (GAP, BAR_Y, W - 2 * GAP, BAR_H), BAR_H / 2, "glass-panel", 28)]
    parts.append(p.place(("16", "places", "start-here-symbolic"), (GAP + 14, BAR_Y + 8), 16))
    for i in range(3):
        cx, cy = GAP + 52 + i * 26, BAR_Y + BAR_H / 2
        on = i + 1 == workspace
        if on:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{t["accent"]}"/>')
        parts.append(centred((cx, cy + 4), str(i + 1), t["on-accent"] if on else t["muted"], 11.5, 600))
    for i, (ctx, name) in enumerate(BAR):
        parts.append(p.symbol(ctx, name, (STATUS_X + i * 26, BAR_Y + 8), 16))
    parts.append(text((W - GAP - 74, BAR_Y + 21), clock, t["ink"], 12.5, 600))
    return "".join(parts)


def dock_box() -> tuple[float, float]:
    """Left edge and width of the dock."""
    w = DOCK_PAD * 2 + len(DOCK) * DOCK_ICON + (len(DOCK) - 1) * DOCK_PAD
    return (W - w) / 2, w


def dock_icon_centre(name: str) -> tuple[float, float]:
    """Where the pointer goes to click an app in the dock."""
    x0, _ = dock_box()
    i = [n for n, _ in DOCK].index(name)
    return x0 + DOCK_PAD + i * (DOCK_ICON + DOCK_PAD) + DOCK_ICON / 2, DOCK_Y + DOCK_PAD + DOCK_ICON / 2


def dock(p: Paint, running: set[str], hover: str, lift: float) -> str:
    """The dock: Ceramic icons on glass-dock, a dot under running apps, the hovered one lifted."""
    x0, w = dock_box()
    fid = p.uid("sh")
    parts = [
        shadow(p, fid, 14, 36),
        f'<rect x="{x0}" y="{DOCK_Y}" width="{w}" height="{DOCK_H}" rx="19" fill="#000" filter="url(#{fid})" '
        'opacity="0.6"/>',
        glass(p, (x0, DOCK_Y, w, DOCK_H), 19, "glass-dock", 40),
    ]
    for i, (name, _label) in enumerate(DOCK):
        x = x0 + DOCK_PAD + i * (DOCK_ICON + DOCK_PAD)
        up = lift if name == hover else 0
        size = DOCK_ICON * (1 + 0.10 * up)
        off = (size - DOCK_ICON) / 2
        parts.append(p.app(name, (x - off, DOCK_Y + DOCK_PAD - 5 * up - off), round(size)))
        if name in running:
            dot = f'cx="{x + DOCK_ICON / 2}" cy="{DOCK_Y + DOCK_H - 3}" r="2"'
            parts.append(f'<circle {dot} fill="{p.tokens["ink"]}"/>')
    return "".join(parts)


def cursor(at: tuple[float, float], press: float) -> str:
    """The pointer: a plain arrow, white with a dark edge, pressed slightly smaller."""
    x, y = at
    s = 1 - 0.12 * press
    return (
        f'<g transform="translate({x} {y}) scale({s})">'
        '<path d="M0 0V17.5L4.6 13.4L7.6 20L10.6 18.7L7.7 12.3H13.6Z" fill="#FFFFFF" stroke="#14141F" '
        'stroke-width="1.2" stroke-linejoin="round"/></g>'
    )


def keys(p: Paint, label: str) -> str:
    """The keys being pressed, as caps at the bottom left, so the viewer sees the shortcut."""
    if not label:
        return ""
    t, parts, x = p.tokens, [], GAP + 8
    for cap in label.split():
        w = 14 + len(cap) * 7.4
        parts.append(
            f'<rect x="{x}" y="{H - 56}" width="{w}" height="28" rx="8" fill="{t["glass-elevated"]}" '
            f'stroke="{t["rim"]}"/>' + centred((x + w / 2, H - 37), cap, t["ink"], 12.5, 600)
        )
        x += w + 6
    return "".join(parts)
