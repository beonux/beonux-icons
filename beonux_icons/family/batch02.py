"""Batch 2 of the web family: the audit's remaining P0 meanings with seven
or more uses on the owner's sites, by usage count.

Seventeen are web glyphs moving into the family: each keeps its web name
and its catalogue drawing, so its line file draws the same paths as
``glyphs/<name>.svg``. ``newspaper`` is the drawing ``glyphs/rss.svg``
already shows; ``bank``, ``file-text`` and ``shield`` are new Symbols
(``glyphs.symbols_family``).

The solid, duotone and flat siblings follow batch 1's rules
(``family.batch01``, docs/STYLES.md).
"""

from __future__ import annotations

from ..glyphs.base import circ, poly, rect
from .model import Meaning, duo, fill

# --- interface ---------------------------------------------------------------------------
_LENS = circ(10.5, 10.5, 6.25)
_GLINT = "M8 10.5A2.5 2.5 0 0 1 10.5 8"
SEARCH = Meaning(
    "search",
    "Search",
    "interface",
    "status/search",
    "blue",
    solid=fill(body=_LENS, line="M15.5 15.5L19.5 19.5", cut=_GLINT),
    duotone=duo(circ(10.5, 10.5, 5.5)),
    flat=fill(body=_LENS, line="M15 15L19.5 19.5", cut=_GLINT),
    aliases=("magnifier", "find", "lookup"),
)

_CRESCENT = "M10.99 5.2A7.6 7.6 0 1 0 18.78 13.31A6 6 0 0 1 10.99 5.2Z"
DARK_MODE = Meaning(
    "dark-mode",
    "Dark mode",
    "interface",
    "status/weather-clear-night",
    "amber",
    solid=fill(body=_CRESCENT, line=_CRESCENT),
    duotone=duo(_CRESCENT),
    flat=fill(body=_CRESCENT, soft=_CRESCENT, line="M10.99 5.2A6 6 0 0 0 18.78 13.31"),
    aliases=("moon", "night", "theme-dark"),
)

_RAYS = (
    "M12 3.8V5.6M12 18.4V20.2M3.8 12H5.6M18.4 12H20.2"
    "M6.2 6.2L7.5 7.5M16.5 16.5L17.8 17.8M17.8 6.2L16.5 7.5M7.5 16.5L6.2 17.8"
)
LIGHT_MODE = Meaning(
    "light-mode",
    "Light mode",
    "interface",
    "status/weather-clear",
    "amber",
    solid=fill(body=circ(12, 12, 4.5), line=_RAYS),
    duotone=duo(circ(12, 12, 3.6)),
    flat=fill(body=circ(12, 12, 4.25), line=_RAYS),
    aliases=("sun", "day", "theme-light"),
)

_BARS = ("M4.5 6.5H19.5", "M4.5 12H19.5", "M4.5 17.5H19.5")
MENU = Meaning(
    "menu",
    "Menu",
    "interface",
    "actions/open-menu",
    "neutral-mid",
    solid=fill(line=_BARS),
    duotone=duo(rect(3, 10, 18, 4, 2)),
    flat=fill(soft=(_BARS[0], _BARS[2]), line=_BARS[1]),
    aliases=("hamburger", "navigation-menu", "bars"),
)

_DOWN = ("M7.5 10L12 14.5", "M12 14.5L16.5 10")
CHEVRON_DOWN = Meaning(
    "chevron-down",
    "Chevron down",
    "arrows",
    "actions/pan-down",
    "neutral-mid",
    solid=fill(line="M7.5 10L12 14.5L16.5 10"),
    duotone=duo(poly(7.5, 10, 12, 14.5, 16.5, 10, closed=True)),
    flat=fill(soft=_DOWN[0], line=_DOWN[1]),
    aliases=("caret-down", "expand-more", "disclosure-down"),
)

_UP = ("M7.5 14L12 9.5", "M12 9.5L16.5 14")
CHEVRON_UP = Meaning(
    "chevron-up",
    "Chevron up",
    "arrows",
    "actions/pan-up",
    "neutral-mid",
    solid=fill(line="M7.5 14L12 9.5L16.5 14"),
    duotone=duo(poly(7.5, 14, 12, 9.5, 16.5, 14, closed=True)),
    flat=fill(soft=_UP[0], line=_UP[1]),
    aliases=("caret-up", "expand-less", "disclosure-up"),
)

CLOSE = Meaning(
    "close",
    "Close",
    "interface",
    "actions/window-close",
    "neutral-mid",
    solid=fill(line=("M7 7L17 17", "M17 7L7 17")),
    duotone=duo(circ(12, 12, 6.5)),
    flat=fill(soft="M7 7L17 17", line="M17 7L7 17"),
    aliases=("x", "dismiss", "x-mark"),
)

_PROMPT = "M5.5 8L10.5 12L5.5 16"
TERMINAL = Meaning(
    "terminal",
    "Terminal",
    "development",
    "apps/kitty",
    "violet",
    solid=fill(line=(_PROMPT, "M12.5 16H18.5")),
    duotone=duo(poly(5.5, 8, 10.5, 12, 5.5, 16, closed=True)),
    flat=fill(soft=_PROMPT, line="M12.5 16H18.5"),
    aliases=("console", "command-line", "prompt"),
)

_REPEAT_TOP = ("M4 13.5V10A2.5 2.5 0 0 1 6.5 7.5H19.5", "M17 10L19.5 7.5L17 5")
_REPEAT_LOW = ("M20 10.5V14A2.5 2.5 0 0 1 17.5 16.5H4.5", "M7 14L4.5 16.5L7 19")
REPEAT = Meaning(
    "repeat",
    "Repeat",
    "arrows",
    "actions/media-playlist-repeat",
    "teal",
    solid=fill(line=_REPEAT_TOP + _REPEAT_LOW),
    duotone=duo(rect(4, 7.5, 16, 9, 2.5)),
    flat=fill(soft=_REPEAT_TOP, line=_REPEAT_LOW),
    aliases=("loop", "recurring", "repeat-all"),
)

_TRAY = "M4.5 13.5V18.5A2 2 0 0 0 6.5 20.5H17.5A2 2 0 0 0 19.5 18.5V13.5"
_DROP = ("M12 3.5V14.5", "M8.5 11L12 14.5L15.5 11")
DOWNLOAD = Meaning(
    "download",
    "Download",
    "arrows",
    "actions/document-save",
    "teal",
    solid=fill(line=(_TRAY, *_DROP)),
    duotone=duo(_TRAY + "Z"),
    flat=fill(soft=_TRAY, line=_DROP),
    aliases=("save", "arrow-down-to-tray", "get"),
)

# --- status ---------------------------------------------------------------------------
_DISC = circ(12, 12, 8.5)
COMPLETED = Meaning(
    "completed",
    "Completed",
    "notifications",
    "status/process-completed",
    "green",
    solid=fill(body=_DISC, cut=poly(8.2, 12.3, 10.8, 14.8, 15.8, 9.5)),
    duotone=duo(_DISC),
    flat=fill(body=_DISC, line=poly(8.2, 12.3, 10.8, 14.8, 15.8, 9.5)),
    aliases=("circle-check", "check-circle", "success", "done"),
)

_DIAL = circ(12, 12, 8)
INFO = Meaning(
    "info",
    "Information",
    "notifications",
    "status/dialog-information",
    "blue",
    solid=fill(body=_DIAL, cut="M12 11.5V16", hole=circ(12, 8, 1.25)),
    duotone=duo(_DIAL),
    flat=fill(body=_DIAL, line="M12 11.5V16", detail=circ(12, 8, 1.25)),
    aliases=("circle-info", "info-circle", "information"),
)

_HANDS = poly(12, 7.5, 12, 12, 15, 14)
CLOCK = Meaning(
    "clock",
    "Clock",
    "time",
    "apps/clock",
    "amber",
    solid=fill(body=_DIAL, cut=_HANDS),
    duotone=duo(_DIAL),
    flat=fill(body=_DIAL, line=_HANDS),
    aliases=("time", "hour", "clock-3"),
)

# --- security ---------------------------------------------------------------------------
_LOCK_BODY = rect(5, 10, 14, 10, 2.5)
_SHACKLE = "M8.5 10V8A3.5 3.5 0 0 1 15.5 8V10"
LOCK = Meaning(
    "lock",
    "Lock",
    "security",
    "status/lock",
    "green",
    solid=fill(body=_LOCK_BODY, line=_SHACKLE, hole=circ(12, 15, 1.5)),
    duotone=duo(rect(5.5, 10.5, 13, 9, 2.2)),
    flat=fill(body=_LOCK_BODY, line=_SHACKLE, detail=circ(12, 15, 1.5)),
    aliases=("locked", "padlock", "lock-closed"),
)

_SHIELD = "M12 4.2L18 6.6V11.6C18 15.4 15.4 18.4 12 19.8C8.6 18.4 6 15.4 6 11.6V6.6Z"
_SHIELD_HALF = "M12 3.1L19 5.9V11.6C19 16 16.1 19.5 12 21.1Z"
SHIELD = Meaning(
    "shield",
    "Shield",
    "security",
    "actions/shield",
    "green",
    solid=fill(body=_SHIELD, line=_SHIELD),
    duotone=duo("M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z"),
    flat=fill(body=_SHIELD, soft=_SHIELD, detail=_SHIELD_HALF),
    aliases=("protection", "guard", "defence"),
)

# --- documents and communication ----------------------------------------------------------
_SHEET = "M4 4H16V17.75A1.25 1.25 0 0 0 17.25 19H6A2 2 0 0 1 4 17Z"
_COLUMN = "M16 8H20V17.5A1.5 1.5 0 0 1 18.5 19H16Z"
_PHOTO = rect(7, 7, 6, 4, 0.6)
_COPY = ("M7 14H13", "M7 17H11")
NEWSPAPER = Meaning(
    "newspaper",
    "News",
    "files",
    "mimetypes/internet-feed",
    "blue",
    solid=fill(
        body=(_SHEET, _COLUMN),
        hole=_PHOTO,
        cut=(*_COPY, "M16 9.5V16.5"),
        small=fill(body=(_SHEET, _COLUMN), hole=_PHOTO, cut=("M7 15H13", "M16 9.5V16.5")),
    ),
    duotone=duo("M4.5 4.5H15.5V18C15.5 18.8 16.2 19.5 17 19.5H6.5C5.4 19.5 4.5 18.6 4.5 17.5Z"),
    flat=fill(
        body=_SHEET,
        detail=(_COLUMN, _PHOTO),
        line=_COPY,
        small=fill(body=_SHEET, detail=(_COLUMN, _PHOTO), line="M7 15H13"),
    ),
    aliases=("rss", "feed", "news"),
)

_PAGE = "M7 3H13V7.5A1.5 1.5 0 0 0 14.5 9H19V19A2 2 0 0 1 17 21H7A2 2 0 0 1 5 19V5A2 2 0 0 1 7 3Z"
_FLAP = "M15 3.6L18.4 7H15.5A0.5 0.5 0 0 1 15 6.5Z"
_TEXT = ("M9 12H15", "M9 15H15", "M9 18H13")
_TEXT_SMALL = ("M9 13H15", "M9 17H13")  # 16 px: two lines, so the gaps stay open
FILE_TEXT = Meaning(
    "file-text",
    "Text file",
    "files",
    "actions/file-text",
    "blue",
    solid=fill(body=(_PAGE, _FLAP), cut=_TEXT, small=fill(body=(_PAGE, _FLAP), cut=_TEXT_SMALL)),
    duotone=duo("M7 3.5H13.5L18.5 8.5V18.5A2 2 0 0 1 16.5 20.5H7.5A2 2 0 0 1 5.5 18.5V5A1.5 1.5 0 0 1 7 3.5Z"),
    flat=fill(body=_PAGE, detail=_FLAP, line=_TEXT, small=fill(body=_PAGE, detail=_FLAP, line=_TEXT_SMALL)),
    aliases=("document", "text-file", "file-lines"),
)

_FRONT = (
    "M5.5 4H13C14.1 4 15 4.9 15 6V10.5C15 11.6 14.1 12.5 13 12.5H8.5"
    "L5.5 15V12.5C4.4 12.5 3.5 11.6 3.5 10.5V6C3.5 4.9 4.4 4 5.5 4Z"
)
_BACK = (
    "M16.5 9H18.5A2 2 0 0 1 20.5 11V15.5A2 2 0 0 1 18.5 17.5V20L15.5 17.5"
    "H11A2 2 0 0 1 9 15.5V14H15A1.5 1.5 0 0 0 16.5 12.5Z"
)
CHAT = Meaning(
    "chat",
    "Chat",
    "communication",
    "actions/chat",
    "blue",
    solid=fill(body=(_FRONT, _BACK)),
    duotone=duo(_FRONT),
    flat=fill(body=_FRONT, detail=_BACK),
    aliases=("message-circle", "message-square", "messages", "conversation"),
)

_GORES = "M12 3.5C8.4 7.2 8.4 16.8 12 20.5C15.6 16.8 15.6 7.2 12 3.5Z"  # cut through: the globe in gores
_BUBBLE = "M4.64 16.25A8.5 8.5 0 1 1 7.75 19.36L4 20.5Z"
_MERIDIAN = "M12 5.5C9 8.8 9 15.2 12 18.5C15 15.2 15 8.8 12 5.5Z"
LANGUAGE = Meaning(
    "language",
    "Language",
    "communication",
    "actions/language",
    "blue",
    solid=fill(body=_BUBBLE, line=_BUBBLE, cut=(_GORES, "M3 12H21")),
    duotone=duo(_BUBBLE),
    flat=fill(body=_BUBBLE, soft=_BUBBLE, line=(_MERIDIAN, "M5 12H19")),
    aliases=("languages", "translate", "locale"),
)

_GLOBE = circ(12, 12, 8)
_GLOBE_LENS = "M12 6C9 8.4 9 15.6 12 18C15 15.6 15 8.4 12 6Z"
GLOBE = Meaning(
    "globe",
    "Globe",
    "communication",
    "apps/internet-web-browser",
    "teal",
    solid=fill(body=_GLOBE, cut=(_GORES, "M3 12H21")),
    duotone=duo(_GLOBE),
    flat=fill(body=_GLOBE, line=(_GLOBE_LENS, "M5 12H19")),
    aliases=("earth", "world", "globe-2", "international", "website"),
)

# --- development and data ---------------------------------------------------------------
_BRACKETS = ("M8.5 7L4.5 12L8.5 17", "M15.5 7L19.5 12L15.5 17")
_BRACKETS_SMALL = ("M9.5 6L3.8 12L9.5 18", "M14.5 6L20.2 12L14.5 18")
CODE = Meaning(
    "code",
    "Code",
    "development",
    "actions/code",
    "violet",
    solid=fill(line=(*_BRACKETS, "M12 6.5V17.5"), small=fill(line=_BRACKETS_SMALL)),
    duotone=duo(
        (poly(8.5, 7, 4.5, 12, 8.5, 17, closed=True), poly(15.5, 7, 19.5, 12, 15.5, 17, closed=True)),
        small=duo((poly(9.5, 6, 3.8, 12, 9.5, 18, closed=True), poly(14.5, 6, 20.2, 12, 14.5, 18, closed=True))),
    ),
    flat=fill(soft=_BRACKETS, line="M12 6.5V17.5", small=fill(soft=_BRACKETS_SMALL[0], line=_BRACKETS_SMALL[1])),
    aliases=("code-xml", "source-code", "brackets"),
)

_PINS = (
    "M9 3.6V6.5M12 3.6V6.5M15 3.6V6.5M9 17.5V20.4M12 17.5V20.4M15 17.5V20.4"
    "M3.6 9H6.5M3.6 12H6.5M3.6 15H6.5M17.5 9H20.4M17.5 12H20.4M17.5 15H20.4"
)
_PINS_SMALL = "M9.5 3.6V6.5M14.5 3.6V6.5M9.5 17.5V20.4M14.5 17.5V20.4"
_CHIP = rect(6, 6, 12, 12, 2.5)
_DIE = rect(10, 10, 4, 4, 0.8)
CPU = Meaning(
    "cpu",
    "Processor",
    "devices",
    "apps/beonux-hardware",
    "neutral-mid",
    solid=fill(body=_CHIP, line=_PINS, cut=_DIE, small=fill(body=_CHIP, line=_PINS_SMALL, hole=_DIE)),
    duotone=duo(rect(6.5, 6.5, 11, 11, 2.2)),
    flat=fill(
        body=_CHIP, line=_PINS, detail=rect(9.5, 9.5, 5, 5, 1), small=fill(body=_CHIP, line=_PINS_SMALL, detail=_DIE)
    ),
    aliases=("processor", "chip", "microchip", "hardware"),
)

_COLUMNS = (rect(5, 12, 4, 6, 1), rect(10, 8, 4, 10, 1), rect(15, 5, 4, 13, 1))
_COLUMNS_SMALL = (rect(4.5, 12, 4, 5, 1), rect(10, 8, 4, 9, 1), rect(15.5, 5, 4, 12, 1))  # 16 px: wider gaps
CHART_BAR = Meaning(
    "chart-bar",
    "Bar chart",
    "charts",
    "actions/chart-bar",
    "lime",
    solid=fill(body=_COLUMNS, line="M4 20H20", small=fill(body=_COLUMNS_SMALL, line="M4 20H20")),
    duotone=duo(
        (
            rect(5.5, 12.5, 3.2, 6, 0.8),
            rect(10.4, 8.5, 3.2, 10, 0.8),
            rect(15.3, 5, 3.2, 13.5, 0.8),
        )
    ),
    flat=fill(body=_COLUMNS, line="M4 20H20", small=fill(body=_COLUMNS_SMALL, line="M4 20H20")),
    aliases=("bar-chart", "chart-column", "statistics"),
)

# --- finance ------------------------------------------------------------------------------
_PEDIMENT = poly(12, 3.5, 20, 7.5, 4, 7.5, closed=True)
_PILLARS = "M7 10.5V16.5M12 10.5V16.5M17 10.5V16.5"
BANK = Meaning(
    "bank",
    "Bank",
    "finance",
    "actions/bank",
    "green",
    solid=fill(body=_PEDIMENT, line=(_PEDIMENT, _PILLARS, "M4 19.5H20")),
    duotone=duo(_PEDIMENT),
    flat=fill(body=_PEDIMENT, soft=(_PEDIMENT, _PILLARS), line="M4 19.5H20"),
    aliases=("landmark", "institution", "bank-building"),
)

BATCH: tuple[Meaning, ...] = (
    SEARCH,
    DARK_MODE,
    LIGHT_MODE,
    MENU,
    CHEVRON_DOWN,
    CLOSE,
    NEWSPAPER,
    LANGUAGE,
    BANK,
    CODE,
    CHAT,
    GLOBE,
    TERMINAL,
    FILE_TEXT,
    COMPLETED,
    CPU,
    CHEVRON_UP,
    CLOCK,
    LOCK,
    SHIELD,
    REPEAT,
    CHART_BAR,
    INFO,
    DOWNLOAD,
)
