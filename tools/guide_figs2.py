"""The guideline figures for appearances, places, devices, states and RTL."""

from __future__ import annotations

from beonux_icons import render

from .guide_draw import DARK, LIGHT, Style, document, find, icon_svg, nest, panel, text
from .guide_figs import BOTTOM, CORE, FULL, TOP, _apps, _row

LEFT, RIGHT = (40, 40, 750, 820), (810, 40, 750, 820)

APPEARANCES = (  # label, theme, panel colours
    ("Default", "beonux", LIGHT),
    ("Dark", "beonux-dark", DARK),
    ("Mono Light", "beonux-mono", LIGHT),
    ("Mono", "beonux-mono-dark", DARK),
    ("Tinted Light", "beonux-tinted", LIGHT),
    ("Tinted", "beonux-tinted-dark", DARK),
)


def dark_mode() -> str:
    """The same icons in Porcelain and in Dusk: the light rim, the silver tile, paper, folders."""
    items = [
        *_apps("kitty", "beonux-ctl"),
        (find("places", "folder-projects"), "Folder"),
        (find("mimetypes", "text-x-generic"), "Document"),
        (find("apps", "preferences-desktop-theme"), "Badge"),
    ]
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, DARK[1])
    body += _row(items, (40, 120, 1520), 170, "beonux", LIGHT)
    body += _row(items, (40, 550, 1520), 170, "beonux-dark", DARK)
    return document(body, LIGHT[0])


def appearances() -> str:
    """Default, Dark, Mono and Tinted, side by side."""
    icons = [find("apps", n) for n in CORE[:3]]
    body, col = "", 250
    for j, (label, theme, c) in enumerate(APPEARANCES):
        x = 50 + j * (col + 10)
        body += panel((x, 40, col, 820), c[1], 24)
        for i, icon in enumerate(icons):
            body += nest(icon_svg(icon, FULL, theme), f"ap{j}{i}-", (x + 50, 110 + i * 210), 150)
        body += text(label, (x + col / 2, 790), Style(c[2], 22, 600))
    return document(body, LIGHT[0])


FOLDER_THEMES = ("beonux", "beonux-coral", "beonux-green", "beonux-gilt", "beonux-rose", "beonux-graphite")
DOCUMENTS = ("text-x-generic", "x-office-spreadsheet", "x-office-presentation", "image-x-generic", "audio-x-generic")


def folders_and_documents() -> str:
    """Folders in the accent presets, and documents told apart by hue and metaphor."""
    folder = find("places", "folder-projects")
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, LIGHT[1])
    gap = (1520 - 6 * 160) / 7
    for i, theme in enumerate(FOLDER_THEMES):
        x = 40 + gap + i * (160 + gap)
        body += nest(icon_svg(folder, FULL, theme), f"f{i}-", (x, 110), 160)
        body += text(theme.removeprefix("beonux-").capitalize() if i else "Default", (x + 80, 320), Style(LIGHT[3], 19))
    docs = [(find("mimetypes", n), find("mimetypes", n).title) for n in DOCUMENTS]
    body += _row(docs, (40, 545, 1520), 170, "beonux", LIGHT)
    return document(body, LIGHT[0])


DEVICES = ("computer-laptop", "computer", "phone", "audio-headphones", "camera-photo", "drive-harddisk")


def devices() -> str:
    """Devices as glazed objects without a plate, in both appearances."""
    items = [(find("devices", n), "") for n in DEVICES]
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, DARK[1])
    body += _row(items, (40, 140, 1520), 150, "beonux", LIGHT)
    body += _row(items, (40, 570, 1520), 150, "beonux-dark", DARK)
    return document(body, LIGHT[0])


STATUS = ("dialog-information", "dialog-warning", "dialog-error", "security-high", "security-low")
EMBLEMS = ("emblem-default", "emblem-important", "emblem-urgent", "emblem-favorite", "emblem-shared")


def status_and_emblems() -> str:
    """Status art in its tokens, and file emblems, in both appearances."""
    status = [(find("status", n), "") for n in STATUS]
    emblems = [(find("emblems", n), "") for n in EMBLEMS]
    body = panel(LEFT, LIGHT[1]) + panel(RIGHT, DARK[1])
    for x0, v, c in ((40, "beonux", LIGHT), (810, "beonux-dark", DARK)):
        body += _row(status, (x0, 230, 750), 96, v, c)
        body += _row(emblems, (x0, 560, 750), 96, v, c)
    return document(body, LIGHT[0])


BADGES = (
    "preferences-system-network",
    "preferences-system-bluetooth",
    "preferences-desktop-display",
    "preferences-system-sound",
    "preferences-system-power",
    "preferences-system-notifications",
    "preferences-desktop-theme",
    "preferences-desktop-keyboard",
)


def settings_badges() -> str:
    """Settings badges as a sidebar list, in both appearances."""
    body = panel(LEFT, LIGHT[1]) + panel(RIGHT, DARK[1])
    for x0, v, c in ((40, "beonux", LIGHT), (810, "beonux-dark", DARK)):
        for i, name in enumerate(BADGES):
            icon, y = find("apps", name), 95 + i * 92
            body += nest(icon_svg(icon, FULL, v), f"b{x0}{i}-", (x0 + 110, y), 64)
            body += text(icon.title, (x0 + 200, y + 42), Style(c[2], 26, 500, "start"))
    return document(body, LIGHT[0])


RTL = (
    ("actions", "go-next"),
    ("actions", "edit-undo"),
    ("actions", "format-indent-more"),
    ("actions", "media-playback-start"),
)
KEPT = (("status", "security-high"), ("apps", "clock"))


def right_to_left() -> str:
    """Directional icons and their mirrored twins; objects and marks stay as they are."""
    body = panel((40, 40, 1520, 540), LIGHT[1]) + panel((40, 620, 1520, 240), LIGHT[1])
    for r, (label, mirror) in enumerate((("Left to right", False), ("Right to left", True))):
        y = 150 + r * 210
        body += text(label, (100, y + 60), Style(LIGHT[3], 24, 600, "start"))
        for i, (ctx, name) in enumerate(RTL):
            art = render.symbolic(find(ctx, name).symbolic_glyph, 48, name, mirror).replace("currentColor", LIGHT[2])
            body += nest(art, f"r{r}{i}-", (480 + i * 260, y), 120)
    body += text("Not mirrored", (100, 755), Style(LIGHT[3], 24, 600, "start"))
    for i, (ctx, name) in enumerate(KEPT):
        body += nest(icon_svg(find(ctx, name), FULL), f"k{i}-", (480 + i * 260, 680), 130)
    return document(body, LIGHT[0])


PRESENCE = ("user-available", "user-away", "user-idle", "user-busy", "user-invisible", "user-offline")


def accessibility() -> str:
    """Presence states keep their meaning without colour."""
    colour = [(find("status", n), find("status", n).title) for n in PRESENCE]
    body = panel(TOP, LIGHT[1]) + panel(BOTTOM, LIGHT[1])
    body += _row(colour, (40, 110, 1520), 140, "beonux", LIGHT)
    for i, (icon, label) in enumerate(colour):
        x = 40 + (1520 - 6 * 140 - 5 * 84) / 2 + i * 224
        art = render.symbolic(icon.symbolic_glyph, 48, label).replace("currentColor", LIGHT[2])
        body += nest(art, f"m{i}-", (x, 540), 140)
        body += text(label, (x + 70, 714), Style(LIGHT[3], 19))
    return document(body, LIGHT[0])


FIGURES = {
    "dark-mode": dark_mode,
    "appearances": appearances,
    "folders-and-documents": folders_and_documents,
    "devices": devices,
    "status-and-emblems": status_and_emblems,
    "settings-badges": settings_badges,
    "right-to-left": right_to_left,
    "accessibility": accessibility,
}
