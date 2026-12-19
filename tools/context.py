"""Render the built icons in context, one SVG per theme.

Usage: .venv/bin/python -m tools.context <themes-dir> <out-dir> --wallpaper-light W --wallpaper-dark W

A contact sheet flatters everything. This puts the real built files where
beonux shows them, at their real sizes: a Settings sidebar (badges at 28 px),
a file list at 16 px, the bar at 1x (16 px Symbols over glass on the
wallpaper) and the dock (44 px app icons over glass). Each scene is drawn on
the Design System's own surfaces (`surface-page`, `surface-card`, `glass-*`).
Wallpapers are the Design System's Fold pictures, passed in by path.
"""

from __future__ import annotations

import argparse
import base64
from pathlib import Path

from beonux_icons import palette, render
from tools.svgsheet import _nest

# Design System tokens per theme (tokens.json, palette v2).
SURFACE = {
    "light": {"page": "#F2ECE3", "card": "#FBF8F3", "ink": "#2A2320", "muted": "#695C53", "select": "#4A4EB0"},
    "dark": {"page": "#0D0D18", "card": "#16172A", "ink": "#F1F0F8", "muted": "#A6A6C2", "select": "#5357C6"},
}
GLASS = {
    "light": {"panel": "rgba(250,246,240,0.72)", "dock": "rgba(246,240,231,0.66)", "rim": "rgba(74,58,46,0.12)"},
    "dark": {"panel": "rgba(22,21,35,0.70)", "dock": "rgba(20,19,32,0.62)", "rim": "rgba(168,172,230,0.16)"},
}
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
FONT = 'font-family="Inter, sans-serif"'
SIDEBAR = [
    ("apps", "preferences-system-network", "Network"),
    ("apps", "preferences-system-bluetooth", "Bluetooth"),
    ("apps", "preferences-desktop-display", "Display"),
    ("apps", "preferences-system-sound", "Sound"),
    ("apps", "preferences-system-power", "Power"),
    ("apps", "preferences-system-notifications", "Notifications"),
    ("apps", "preferences-desktop-theme", "Appearance"),
    ("apps", "preferences-desktop-wallpaper", "Background"),
    ("apps", "preferences-system-privacy", "Privacy"),
    ("apps", "preferences-system-time", "Date and Time"),
    ("apps", "locale", "Language and Region"),
    ("apps", "system-users", "Users"),
]
FILES = [
    ("places", "folder", "Projects"),
    ("places", "folder-git", "beonux-icons"),
    ("places", "folder-download", "Downloads"),
    ("mimetypes", "text-x-python", "build.py"),
    ("mimetypes", "text-rust", "main.rs"),
    ("mimetypes", "application-toml", "Cargo.toml"),
    ("mimetypes", "image-png", "screenshot.png"),
    ("mimetypes", "video-mp4", "demo.mp4"),
    ("mimetypes", "audio-flac", "track.flac"),
    ("mimetypes", "application-pdf", "invoice.pdf"),
    ("mimetypes", "application-zip", "backup.zip"),
    ("mimetypes", "application-x-executable", "beonux-ctl"),
    ("devices", "drive-harddisk-nvme", "Internal disk"),
    ("devices", "media-removable", "USB stick"),
]
BAR = [
    ("status", "network-wireless-signal-excellent"),
    ("status", "network-vpn-connected"),
    ("status", "bluetooth"),
    ("status", "audio-volume-high"),
    ("status", "microphone-in-use"),
    ("status", "battery-level-80"),
    ("status", "do-not-disturb"),
]
SELECTED = 2  # sidebar row shown as the current pane
DOCK = ["yazi", "kitty", "helix", "beonux-apps", "beonux-ctl", "beonux-updates", "beonux-security", "calendar", "maps"]


class Icons:
    """Built icon files, looked up the way a theme does: own theme, then beonux."""

    def __init__(self, root: Path, theme: str) -> None:
        """Look in the theme's own directory first, then beonux; ink symbolics like the shell."""
        self.dirs = [root / ("beonux-dark" if theme == "dark" else "beonux"), root / "beonux"]
        self.ink = SURFACE[theme]["ink"]
        t = palette.THEMES[theme]
        self.status = {"error": t["status-critical"], "warning": t["status-warn"], "success": t["status-ok"]}
        self.n = 0

    def place(self, ref: tuple[str, str, str], at: tuple[float, float], px: int) -> str:
        """The icon (folder, context, name) nested at `at`, sized `px`."""
        folder, ctx, name = ref
        x, y = at
        for d in self.dirs:
            path = d / folder / ctx / f"{name}.svg"
            if path.exists():
                break
        else:
            return ""
        svg = path.read_text(encoding="utf-8")
        for cls, colour in self.status.items():  # what GTK does with the status classes
            svg = svg.replace(f'class="{cls}" fill="currentColor"', f'class="{cls}" fill="{colour}"')
        svg = svg.replace("currentColor", self.ink)
        svg = svg.replace("<svg ", f'<svg width="{px}" height="{px}" ', 1) if 'width="' not in svg[:200] else svg
        svg = _resize(svg, px)
        self.n += 1
        return _nest(svg, f"c{self.n}-", x, y)


def _resize(svg: str, px: int) -> str:
    head, sep, rest = svg.partition(">")
    for attr in ("width", "height"):
        start = head.find(f' {attr}="')
        if start >= 0:
            end = head.find('"', start + len(attr) + 3)
            head = head[:start] + f' {attr}="{px}"' + head[end + 1 :]
    return head + sep + rest


def _text(at: tuple[float, float], text: str, colour: str, size: float = 13.5, weight: int = 400) -> str:
    x, y = at
    return (
        f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" '
        f'fill="{colour}">{render.esc(text)}</text>'
    )


def sidebar(icons: Icons, theme: str, x: float, y: float) -> str:
    """Settings sidebar: 28 px badges, one selected row."""
    s = SURFACE[theme]
    parts = [f'<rect x="{x}" y="{y}" width="260" height="{len(SIDEBAR) * 40 + 24}" rx="14" fill="{s["card"]}"/>']
    for i, (ctx, name, label) in enumerate(SIDEBAR):
        top = y + 12 + i * 40
        if i == SELECTED:
            parts.append(f'<rect x="{x + 8}" y="{top}" width="244" height="36" rx="8" fill="{s["select"]}"/>')
        colour = "#FFFFFF" if i == SELECTED else s["ink"]
        parts.append(icons.place(("32", ctx, name), (x + 16, top + 4), 28))
        parts.append(_text((x + 56, top + 23), label, colour))
    return "".join(parts)


def file_list(icons: Icons, theme: str, x: float, y: float) -> str:
    """File manager rows at 16 px, list-view density."""
    s = SURFACE[theme]
    parts = [f'<rect x="{x}" y="{y}" width="300" height="{len(FILES) * 26 + 16}" rx="14" fill="{s["card"]}"/>']
    for i, (ctx, name, label) in enumerate(FILES):
        top = y + 8 + i * 26
        parts.append(icons.place(("16", ctx, name), (x + 14, top + 5), 16))
        parts.append(_text((x + 40, top + 18), label, s["ink"], 13))
    return "".join(parts)


def _wallpaper(data: str, box: tuple[float, float, float, float], clip: str, blur: float) -> str:
    x, y, w, h = box
    return (
        f'<g clip-path="url(#{clip})"><image href="data:{data}" x="{x}" y="{y}" '
        f'width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" filter="url(#{clip}-blur)"/></g>'
        f'<filter id="{clip}-blur" x="-5%" y="-5%" width="110%" height="110%">'
        f'<feGaussianBlur stdDeviation="{blur}"/></filter>'
    )


def desktop(icons: Icons, theme: str, data: str, x: float, y: float) -> str:
    """Wallpaper with the bar (1x, 16 px Symbols) and the dock (44 px icons) on glass."""
    w, h, g = 720, 405, GLASS[theme]
    bar_w, dock_w = w - 24, len(DOCK) * 52 + 8
    dock_x = x + (w - dock_w) / 2
    parts = [
        f'<clipPath id="bar-{theme}"><rect x="{x + 12}" y="{y + 8}" width="{bar_w}" height="32" rx="16"/></clipPath>',
        f'<clipPath id="dock-{theme}"><rect x="{dock_x}" y="{y + h - 72}" width="{dock_w}" height="60" rx="19"/>'
        "</clipPath>",
        f'<image href="data:{data}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>',
        _wallpaper(data, (x, y, w, h), f"bar-{theme}", 14),
        f'<rect x="{x + 12}" y="{y + 8}" width="{bar_w}" height="32" rx="16" fill="{g["panel"]}" stroke="{g["rim"]}"/>',
        _wallpaper(data, (x, y, w, h), f"dock-{theme}", 20),
        f'<rect x="{dock_x}" y="{y + h - 72}" width="{dock_w}" height="60" rx="19" fill="{g["dock"]}" '
        f'stroke="{g["rim"]}"/>',
        _text((x + w - 64, y + 29), "21:48", SURFACE[theme]["ink"], 12.5, 600),
    ]
    parts.append(icons.place(("16", "places", "start-here-symbolic"), (x + 30, y + 16), 16))
    for i, (ctx, name) in enumerate(BAR):
        parts.append(icons.place(("16", ctx, f"{name}-symbolic"), (x + w - 96 - (len(BAR) - i) * 26, y + 16), 16))
    for i, name in enumerate(DOCK):
        parts.append(icons.place(("scalable", "apps", name), (dock_x + 8 + i * 52, y + h - 64), 44))
    return "".join(parts)


def scene(root: Path, theme: str, wallpaper: Path) -> str:
    """One theme's page: desktop on top, sidebar and file list below."""
    icons = Icons(root, theme)
    mime = MIME[wallpaper.suffix.lower()]
    data = f"{mime};base64," + base64.b64encode(wallpaper.read_bytes()).decode("ascii")
    s = SURFACE[theme]
    body = (
        _text((24, 34), f"beonux icons in context · {'Dusk' if theme == 'dark' else 'Porcelain'}", s["ink"], 18, 600)
        + desktop(icons, theme, data, 24, 52)
        + _text((24, 490), "Settings sidebar · badges at 28 px", s["muted"], 12)
        + sidebar(icons, theme, 24, 500)
        + _text((312, 490), "File list · 16 px", s["muted"], 12)
        + file_list(icons, theme, 312, 500)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 768 1020" width="768" height="1020"><rect width="100%" height="100%" fill="{s["page"]}"/>'
        f"{body}</svg>\n"
    )


def hero(root: Path, theme: str, wallpaper: Path) -> str:
    """The desktop alone, landscape: the README's demo frame."""
    data = f"{MIME[wallpaper.suffix.lower()]};base64," + base64.b64encode(wallpaper.read_bytes()).decode("ascii")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 720 405" width="720" height="405">{desktop(Icons(root, theme), theme, data, 0, 0)}</svg>\n'
    )


def main() -> None:
    """Write context-<theme>.svg and desktop-<theme>.svg for Porcelain and Dusk."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("themes", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--wallpaper-light", type=Path, required=True)
    ap.add_argument("--wallpaper-dark", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for theme, wallpaper in (("light", args.wallpaper_light), ("dark", args.wallpaper_dark)):
        for name, draw in (("context", scene), ("desktop", hero)):
            path = args.out / f"{name}-{theme}.svg"
            path.write_text(draw(args.themes, theme, wallpaper), encoding="utf-8")
            print(path)


if __name__ == "__main__":
    main()
