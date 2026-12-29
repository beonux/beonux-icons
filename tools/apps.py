"""Windows on the niri strip and what the demo's three apps show inside them.

A window follows the Design Guidelines 0.0.4 (Components, Windows): radius-window
14, shadow-window, no decorations, a 1.5 px focus-ring on the focused one, a
46 px header bar in the window's own surface, sidebars with 30 px rows. Files
shows places and documents, kitty shows the repository's own gate, Settings
shows Appearance with the icon styles side by side. Every icon is a built file.
"""

from __future__ import annotations

from pathlib import Path

from tools.shell import Paint, shadow, text

PLACES = [
    ("user-home", "Home"),
    ("folder-documents", "Documents"),
    ("folder-download", "Downloads"),
    ("folder-pictures", "Pictures"),
    ("folder-music", "Music"),
    ("user-trash", "Trash"),
]
HOME = [
    ("places", "folder", "Projects"),
    ("places", "folder-git", "beonux-icons"),
    ("places", "folder-documents", "Documents"),
    ("places", "folder-download", "Downloads"),
    ("places", "folder-pictures", "Pictures"),
    ("places", "folder-music", "Music"),
    ("mimetypes", "application-pdf", "final-report.pdf"),
    ("mimetypes", "x-office-spreadsheet", "budget.ods"),
    ("mimetypes", "x-office-presentation", "launch.odp"),
    ("mimetypes", "image-png", "fold.png"),
    ("mimetypes", "audio-flac", "track.flac"),
    ("mimetypes", "text-x-python", "build.py"),
]
# The last lines `make check` prints in this repository.
GATE = [
    ("$ ", "make check"),
    ("", "Ran 52 tests in 5.182s"),
    ("", "OK"),
    ("", "inert: 10,646 SVGs, none with forbidden content"),
    ("", "reproducible: both builds byte-identical"),
    ("", "No known vulnerabilities found"),
    ("", "make check: all gates passed"),
    ("$ ", ""),
]
SETTINGS = [
    ("preferences-system-network", "Network"),
    ("preferences-system-bluetooth", "Bluetooth"),
    ("preferences-desktop-display", "Display"),
    ("preferences-system-sound", "Sound"),
    ("preferences-system-power", "Power"),
    ("preferences-system-notifications", "Notifications"),
    ("preferences-desktop-theme", "Appearance"),
    ("preferences-desktop-wallpaper", "Background"),
    ("preferences-system-privacy", "Privacy"),
    ("system-users", "Users"),
]
STYLES = [("", "Default"), ("-mono", "Mono"), ("-tinted", "Tinted")]
MONO = 'font-family="JetBrains Mono, monospace"'


def frame(p: Paint, box: tuple[float, float, float, float], focused: bool, body: str) -> str:
    """A window: shadow, clipped surface with the app's content, and the focus ring."""
    x, y, w, h = box
    clip, fid = p.uid("win"), p.uid("sh")
    ring = (
        f'<rect x="{x - 0.75}" y="{y - 0.75}" width="{w + 1.5}" height="{h + 1.5}" rx="14.75" fill="none" '
        f'stroke="{p.tokens["focus"]}" stroke-width="1.5"/>'
        if focused
        else ""
    )
    return (
        shadow(p, fid, 14, 40)
        + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{p.tokens["card"]}" filter="url(#{fid})"/>'
        + f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
        + f'<g clip-path="url(#{clip})">{body}</g>'
        + ring
    )


def _header(p: Paint, x: float, y: float, w: float, title: str) -> str:
    t = p.tokens
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="46" fill="{t["card"]}"/>'
        f'<path d="M{x} {y + 46.5}H{x + w}" stroke="{t["border"]}"/>' + text((x + 16, y + 28), title, t["ink"], 14, 600)
    )


def _sidebar(p: Paint, box: tuple[float, float, float], rows: list[tuple[str, str]], selected: int, badge: bool) -> str:
    x, y, h = box
    t = p.tokens
    parts = [
        f'<rect x="{x}" y="{y}" width="200" height="{h}" fill="{t["card"]}"/>'
        f'<path d="M{x + 200.5} {y}V{y + h}" stroke="{t["border"]}"/>'
    ]
    for i, (name, label) in enumerate(rows):
        top = y + 12 + i * 34
        if i == selected:
            parts.append(f'<rect x="{x + 8}" y="{top}" width="184" height="30" rx="8" fill="{t["control-hover"]}"/>')
        icon = (
            p.place(("24", "apps", name), (x + 18, top + 5), 20)
            if badge
            else p.symbol("places", name, (x + 20, top + 6), 18)
        )
        parts.append(icon + text((x + 48, top + 20), label, t["ink"], 13))
    return "".join(parts)


def files(p: Paint, box: tuple[float, float, float, float]) -> str:
    """Files at Home: places in the sidebar, folders and documents as 64 px icons."""
    x, y, w, h = box
    t = p.tokens
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t["raised"]}"/>',
        _sidebar(p, (x, y, h), PLACES, 0, badge=False),
        _header(p, x + 201, y, w - 201, "Home"),
    ]
    cols = max(1, int((w - 201 - 24) // 100))
    for i, (ctx, name, label) in enumerate(HOME):
        cx = x + 201 + 16 + (i % cols) * 100 + 50
        cy = y + 64 + (i // cols) * 108
        parts.append(p.place(("scalable", ctx, name), (cx - 32, cy), 64))
        parts.append(
            f'<text x="{cx}" y="{cy + 84}" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" '
            f'fill="{t["ink"]}">{label}</text>'
        )
    return "".join(parts)


def terminal(p: Paint, box: tuple[float, float, float, float]) -> str:
    """kitty at 88% opacity over the strip, showing this repository's gate passing."""
    x, y, w, h = box
    t = p.tokens
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t["page"]}" opacity="0.88"/>']
    for i, (prompt, line) in enumerate(GATE):
        top = y + 34 + i * 22
        colour = t["ink"] if prompt or "passed" in line else t["muted"]
        parts.append(
            f'<text x="{x + 16}" y="{top}" {MONO} font-size="12.5" fill="{colour}" xml:space="preserve">'
            f'<tspan fill="{t["accent"] if p.theme == "light" else "#ACB2FF"}">{prompt}</tspan>{line}</text>'
        )
    last = y + 34 + (len(GATE) - 1) * 22
    parts.append(f'<rect x="{x + 33}" y="{last - 12}" width="8" height="16" fill="{t["ink"]}"/>')
    return "".join(parts)


def _style_card(p: Paint, root: Path, at: tuple[float, float], style: tuple[str, str], selected: bool) -> str:
    x, y = at
    t = p.tokens
    suffix = "-dark" if p.theme == "dark" else ""
    theme_dir = f"beonux{style[0]}{suffix}" if style[0] else ("beonux-dark" if p.theme == "dark" else "beonux")
    saved = p.icons.dirs
    p.icons.dirs = [root / theme_dir, *saved]
    row = "".join(p.app(n, (x + 12 + i * 34, y + 14), 30) for i, n in enumerate(("yazi", "kitty", "beonux-ctl")))
    p.icons.dirs = saved
    edge = f'stroke="{t["accent"]}" stroke-width="2"' if selected else f'stroke="{t["border"]}"'
    return (
        f'<rect x="{x}" y="{y}" width="124" height="84" rx="12" fill="{t["card"]}" {edge}/>'
        + row
        + text((x + 12, y + 70), style[1], t["ink"], 12.5, 600 if selected else 400)
    )


def settings(p: Paint, box: tuple[float, float, float, float], root: Path) -> str:
    """Settings at Appearance: 20 px badges in the sidebar, Dusk and Porcelain, and the icon styles."""
    x, y, w, h = box
    t = p.tokens
    px = x + 201
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{t["raised"]}"/>',
        _sidebar(p, (x, y, h), SETTINGS, 6, badge=True),
        _header(p, px, y, w - 201, "Appearance"),
        text((px + 20, y + 76), "Style", t["muted"], 12, 600),
    ]
    for i, (label, page, card) in enumerate((("Dusk", "#0D0D18", "#1F2036"), ("Porcelain", "#F2ECE3", "#FFFFFF"))):
        cx = px + 20 + i * 134
        on = (i == 0) == (p.theme == "dark")
        edge = f'stroke="{t["accent"]}" stroke-width="2"' if on else f'stroke="{t["border"]}"'
        parts.append(
            f'<rect x="{cx}" y="{y + 88}" width="124" height="84" rx="12" fill="{page}" {edge}/>'
            f'<rect x="{cx + 14}" y="{y + 102}" width="96" height="48" rx="8" fill="{card}"/>'
            + text((cx + 2, y + 192), label, t["ink"], 12.5, 600 if on else 400)
        )
    parts.append(text((px + 20, y + 228), "App icons", t["muted"], 12, 600))
    for i, style in enumerate(STYLES):
        parts.append(_style_card(p, root, (px + 20 + i * 134, y + 240), style, i == 0))
    return "".join(parts)
