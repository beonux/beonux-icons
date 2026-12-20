"""Batch 1 of the web family: the audit's 16 P0 meanings beonux had not
drawn, then 8 P0 meanings it draws but did not export.

Each entry's line style is its catalogue Symbol; the solid, duotone and
flat siblings below are drawn by hand to docs/STYLES.md:

* solid: bodies on whole units (crisp edges at 24 px), slightly inside
  the line drawing's outer edge so a filled shape does not look larger;
  a polygon is drawn 1 unit small and stroked (``line``) to round its
  corners like the line style; knock-outs 2 units wide, walls of at
  least 1 unit.
* duotone: the tone fills the object's main surface, under the strokes.
* flat: body in the hue's top stop, what carries the meaning in the deep
  stop; what sits behind or below is deep too.
"""

from __future__ import annotations

from ..glyphs.actions_kit import head, xform
from ..glyphs.base import circ, poly, rect
from ..glyphs.symbols_family import wrench
from .model import Duotone, Fill, Meaning, duo, fill


def _flip_paths(paths: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(xform(d, lambda x, y: (x, 24 - y), True) for d in paths)


def flipped(art: Fill) -> Fill:
    """A Fill turned over top to bottom (thumbs down from thumbs up)."""
    return Fill(*(_flip_paths(p) for p in (art.body, art.soft, art.detail, art.line, art.cut, art.hole)))


def flipped_tone(art: Duotone) -> Duotone:
    """A Duotone turned over top to bottom."""
    return Duotone(_flip_paths(art.tone))


# --- the 16 new drawings -------------------------------------------------------------
_TRACE = poly(3, 12, 6, 12, 8.5, 7, 12, 18, 14.5, 9.5, 16, 12)
_LOBES = poly(6.5, 12, 8.5, 7.5, 12, 17.5, 14.5, 9.5, 16, 12, closed=True)
ACTIVITY = Meaning(
    "activity",
    "Activity",
    "health",
    "actions/activity",
    "green",
    solid=fill(line=_TRACE, body=circ(19.5, 12, 1.5)),
    duotone=duo((_LOBES, circ(19.5, 12, 2.2))),
    flat=fill(soft=_TRACE, detail=circ(19.5, 12, 1.5)),
    aliases=("pulse", "heart-rate"),
)

_RIGHT = ("M4 8H20", head(20, 8, 0, 3))
_LEFT = ("M20 16H4", head(4, 16, 180, 3))
ARROW_LEFT_RIGHT = Meaning(
    "arrow-left-right",
    "Transfer",
    "arrows",
    "actions/arrow-left-right",
    "teal",
    solid=fill(line=_RIGHT + _LEFT),
    duotone=duo((poly(15.5, 4, 20, 8, 15.5, 12, closed=True), poly(8.5, 12, 4, 16, 8.5, 20, closed=True))),
    flat=fill(soft=_RIGHT, line=_LEFT),
    aliases=("arrows-left-right", "transfer", "exchange"),
)

_BARS_QUIET = ("M4 10.5V13.5", "M20 10V14")
_BARS_LOUD = ("M8 7V17", "M12 4V20", "M16 8V16")
AUDIO_LINES = Meaning(
    "audio-lines",
    "Audio",
    "multimedia",
    "actions/audio-lines",
    "purple",
    solid=fill(line=_BARS_QUIET + _BARS_LOUD),
    duotone=duo("M3.25 12C8 3 16 3 20.75 12C16 21 8 21 3.25 12Z"),
    flat=fill(soft=_BARS_LOUD, line=_BARS_QUIET),
    aliases=("waveform", "audio-waveform"),
)

_NOTE = rect(3, 6, 18, 12, 2)
BANKNOTE = Meaning(
    "banknote",
    "Banknote",
    "finance",
    "actions/banknote",
    "green",
    solid=fill(body=_NOTE, cut=circ(12, 12, 2.75), hole=(circ(6.75, 12, 1), circ(17.25, 12, 1))),
    duotone=duo(_NOTE),
    flat=fill(body=_NOTE, detail=(circ(12, 12, 2.75), circ(6.75, 12, 1), circ(17.25, 12, 1))),
    aliases=("cash", "money", "bill"),
)

_VANE = "M19.5 4.5C12.5 4.5 7.5 9 7.5 16.5C15 16.5 19.5 11.5 19.5 4.5Z"
FEATHER = Meaning(
    "feather",
    "Feather",
    "text",
    "actions/feather",
    "magenta",
    solid=fill(body=_VANE, line="M4 20L8.5 15.5", cut=("M10 14L15.5 8.5", "M12 13.5H14.5")),
    duotone=duo(_VANE),
    flat=fill(body=_VANE, line="M4 20L15 9"),
    aliases=("quill", "lightweight"),
)

_FRONT = "M10 7H14V10A2 2 0 0 0 16 12H19V19A2 2 0 0 1 17 21H10A2 2 0 0 1 8 19V9A2 2 0 0 1 10 7Z"
_FOLD = "M16 7.2L18.8 10H17A1 1 0 0 1 16 9Z"
_BEHIND = "M5 17V6A2 2 0 0 1 7 4H13"
FILES = Meaning(
    "files",
    "Files",
    "files",
    "actions/files",
    "blue",
    solid=fill(body=(_FRONT, _FOLD), line=_BEHIND),
    duotone=duo("M10 7H15L19 11V18.5A2 2 0 0 1 17 20.5H10A2 2 0 0 1 8 18.5V9A2 2 0 0 1 10 7Z"),
    flat=fill(body=_FRONT, detail=_FOLD, line=_BEHIND),
    aliases=("documents", "copy-file"),
)

_BULB = "M9 16.5C9 14 5.5 12.5 5.5 9A6.5 6.5 0 0 1 18.5 9C18.5 12.5 15 14 15 16.5Z"
_CAP = rect(9.5, 18, 5, 3, 1.5)
_GLINT = "M9 9A3.2 3.2 0 0 1 11.5 6"
LIGHTBULB = Meaning(
    "lightbulb",
    "Idea",
    "home",
    "actions/lightbulb",
    "amber",
    solid=fill(body=(_BULB, _CAP), cut=_GLINT),
    duotone=duo("M9.2 16C9.2 13.6 6 12.3 6 9A6 6 0 0 1 18 9C18 12.3 14.8 13.6 14.8 16Z"),
    flat=fill(body=_BULB, detail=_CAP, cut=_GLINT),
    aliases=("idea", "insight", "tip"),
)

_TICKS = (poly(3.5, 6, 5, 7.5, 8, 4.5), poly(3.5, 12, 5, 13.5, 8, 10.5))
_ROWS = ("M11 6H20", "M11 12H20", "M11 18H20")
LIST_CHECKS = Meaning(
    "list-checks",
    "Checklist",
    "text",
    "actions/list-checks",
    "blue",
    solid=fill(line=_TICKS + _ROWS, body=circ(5.5, 18, 1.75)),
    duotone=duo(rect(9.5, 16.5, 11.5, 4, 2)),
    flat=fill(soft=_ROWS, line=_TICKS, detail=circ(5.5, 18, 1.75)),
    aliases=("checklist", "todo", "tasks"),
)

_SCREEN = "M5 4H15A2 2 0 0 1 17 6V7H14A2 2 0 0 0 12 9V15H5A2 2 0 0 1 3 13V6A2 2 0 0 1 5 4Z"
_PHONE = rect(14, 9, 7, 12, 2)
_STAND = ("M8 15V19", "M5.5 19H10.5")
MONITOR_SMARTPHONE = Meaning(
    "monitor-smartphone",
    "Responsive",
    "devices",
    "actions/monitor-smartphone",
    "neutral-mid",
    solid=fill(body=(_SCREEN, _PHONE), line=_STAND, hole=circ(17.5, 18, 1)),
    duotone=duo(rect(14, 9, 7, 11.5, 1.75)),
    flat=fill(body=_SCREEN, detail=_PHONE, line=_STAND, hole=circ(17.5, 18, 1)),
    aliases=("responsive", "devices"),
)

_LENS = circ(10.5, 10.5, 6.25)
_HANDLE = "M15.5 15.5L19.5 19.5"
_TICK = poly(8, 10.5, 9.75, 12.25, 13, 9)
SEARCH_CHECK = Meaning(
    "search-check",
    "Verified search",
    "text",
    "actions/search-check",
    "blue",
    solid=fill(body=_LENS, line=_HANDLE, cut=_TICK),
    duotone=duo(circ(10.5, 10.5, 5.5)),
    flat=fill(body=_LENS, line=(_HANDLE, _TICK)),
    aliases=("review", "verify"),
)

_AWNING = ("M3.5 9L5 4.5H19L20.5 9A2.83 2.83 0 0 1 14.83 9A2.83 2.83 0 0 1 9.17 9A2.83 2.83 0 0 1 3.5 9Z",)
_SHOP = "M5 13H19V21H5Z"
_DOOR = "M10 22V17A2 2 0 0 1 14 17V22Z"
STORE = Meaning(
    "store",
    "Store",
    "buildings",
    "actions/store",
    "coral",
    solid=fill(body=(*_AWNING, _SHOP), hole=_DOOR),
    duotone=duo(_AWNING),
    flat=fill(body=_SHOP, detail=_AWNING, hole=_DOOR),
    aliases=("shop", "storefront", "small-business"),
)

_TOWER = "M8 3H13A2 2 0 0 1 15 5V18.5H6V5A2 2 0 0 1 8 3Z"
_ANNEX = "M16 10H18A2 2 0 0 1 20 12V18.5H16Z"
_WINDOWS = tuple(rect(x, y, 2, 2, 0.5) for y in (5.5, 9, 12.5) for x in (8, 11))
_ENTRY = rect(9.5, 16, 2, 3)
_GROUND = "M3.5 20.5H20.5"
BUILDING = Meaning(
    "building",
    "Organisation",
    "buildings",
    "actions/building",
    "neutral-mid",
    solid=fill(body=(_TOWER, _ANNEX), line=_GROUND, hole=(*_WINDOWS, _ENTRY)),
    duotone=duo("M6 20.5V5.5A2 2 0 0 1 8 3.5H13A2 2 0 0 1 15 5.5V20.5Z"),
    flat=fill(body=_TOWER, detail=(_ANNEX, *_WINDOWS), line=_GROUND, hole=_ENTRY),
    aliases=("building-2", "office", "enterprise", "company"),
)

_HAND = (
    "M8 10.5L11 4.8C11.4 4 12.4 3.8 13 4.4C13.7 5 14 6 13.7 7L13 9.5H18.2A2 2 0 0 1 20.2 11.8"
    "L19.2 18.3A2.6 2.6 0 0 1 16.6 20.5H8Z"
)
_CUFF = rect(3, 10, 4, 11, 1.5)
_UP_SOLID = fill(body=(_HAND, _CUFF))
_UP_TONE = duo(_HAND)
_UP_FLAT = fill(body=_HAND, detail=_CUFF)
THUMBS_UP = Meaning(
    "thumbs-up",
    "Helpful",
    "social",
    "actions/thumbs-up",
    "green",
    solid=_UP_SOLID,
    duotone=_UP_TONE,
    flat=_UP_FLAT,
    aliases=("like", "approve"),
)
THUMBS_DOWN = Meaning(
    "thumbs-down",
    "Not helpful",
    "social",
    "actions/thumbs-down",
    "coral",
    solid=flipped(_UP_SOLID),
    duotone=flipped_tone(_UP_TONE),
    flat=flipped(_UP_FLAT),
    aliases=("dislike",),
)

_SPANNER = wrench(0.6)
WRENCH = Meaning(
    "wrench",
    "Configure",
    "tools",
    "actions/wrench",
    "neutral-mid",
    solid=fill(body=_SPANNER),
    duotone=duo(wrench()),
    flat=fill(body=_SPANNER, line="M11.5 12.5L8 16"),
    aliases=("spanner", "tool", "repair"),
)

_SHELL = "M3 14C3 8.6 7.8 5 13.5 5C18.3 5 21 8.3 21 12C21 14.2 19.8 16 17.5 16H4.5A1.5 1.5 0 0 1 3 14.5Z"
_VENTS = ("M8 9.5L9.3 12", "M12.5 8.5L13.3 11", "M16.8 9.3L17.1 11.8")
_STRAP = "M7 16L9 20H12"
HELMET = Meaning(
    "helmet",
    "Helmet",
    "sport",
    "actions/helmet",
    "teal",
    solid=fill(body=_SHELL, line=_STRAP, cut=_VENTS),
    duotone=duo(
        "M3.5 14C3.5 9 8 5.5 13.5 5.5C18 5.5 20.5 8.5 20.5 12C20.5 14 19.5 15.5 17.5 15.5H5A1.5 1.5 0 0 1 3.5 14Z"
    ),
    flat=fill(body=_SHELL, line=(*_VENTS, _STRAP)),
    aliases=("cycling-helmet", "safety"),
)

# --- 8 drawings beonux already had --------------------------------------------------------
_DISPLAY = rect(3, 4, 18, 13, 2.2)
_NECK = (poly(10.5, 17, 13.5, 17, 14, 19, 10, 19, closed=True), rect(8, 19, 8, 2, 1))
_CHIN = "M3 14H21V14.8A2.2 2.2 0 0 1 18.8 17H5.2A2.2 2.2 0 0 1 3 14.8Z"
MONITOR = Meaning(
    "monitor",
    "Monitor",
    "devices",
    "devices/video-display",
    "neutral-mid",
    solid=fill(body=(_DISPLAY, *_NECK), cut="M6 14H18"),
    duotone=duo("M5.2 4.5H18.8A2.2 2.2 0 0 1 21 6.7V14H3V6.7A2.2 2.2 0 0 1 5.2 4.5Z"),
    flat=fill(body=_DISPLAY, detail=(_CHIN, *_NECK)),
    aliases=("display", "screen", "desktop", "computer", "desktop-computer"),
)

_PLANE = poly(19.5, 4.5, 4.5, 10.5, 10.5, 13.5, 13.5, 19.5, closed=True)
_FAR = poly(19.5, 4.5, 4.5, 10.5, 10.5, 13.5, closed=True)
_NEAR = poly(19.5, 4.5, 10.5, 13.5, 13.5, 19.5, closed=True)
SEND = Meaning(
    "send",
    "Send",
    "mail",
    "actions/mail-send",
    "blue",
    solid=fill(body=_PLANE, line=_PLANE, cut="M17.5 6.5L12 12"),
    duotone=duo(poly(20.5, 3.5, 10.5, 13.5, 13.5, 20.5, closed=True)),
    flat=fill(body=_FAR, soft=_FAR, detail=_NEAR, line=_NEAR, cut="M18.5 5.5L11 13"),
    aliases=("paper-plane", "send-message"),
)

_ARC = "M15.75 18.5A7.5 7.5 0 1 1 18.5 8.25"
_HEAD = "M13.58 7.65L18.5 8.25L19.1 3.34"
REFRESH = Meaning(
    "refresh",
    "Refresh",
    "arrows",
    "actions/view-refresh",
    "teal",
    solid=fill(line=(_ARC, _HEAD)),
    duotone=duo(circ(12, 12, 5.25)),
    flat=fill(soft=_ARC, line=_HEAD),
    aliases=("refresh-cw", "reload", "rotate-cw"),
)

_SHIELD = "M12 4.2L18 6.6V11.6C18 15.4 15.4 18.4 12 19.8C8.6 18.4 6 15.4 6 11.6V6.6Z"
_SHIELD_LINE = "M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z"
_CHECK = poly(9, 12.2, 11, 14.2, 15, 9.8)
SHIELD_CHECK = Meaning(
    "shield-check",
    "Protected",
    "security",
    "apps/beonux-security",
    "green",
    solid=fill(body=_SHIELD, line=_SHIELD, cut=_CHECK),
    duotone=duo(_SHIELD_LINE),
    flat=fill(body=_SHIELD, soft=_SHIELD, line=_CHECK),
    aliases=("security", "verified", "protected"),
)

_WARN_LINE = "M10.26 6.91A2 2 0 0 1 13.74 6.91L19.13 16.52A2 2 0 0 1 17.39 19.5L6.61 19.5A2 2 0 0 1 4.87 16.52Z"
_WARN = "M10.7 7.6A1.5 1.5 0 0 1 13.3 7.6L18.4 16.75A1.5 1.5 0 0 1 17.1 19H6.9A1.5 1.5 0 0 1 5.6 16.75Z"
_BANG = "M12 10V13.5"
_POINT = circ(12, 16.25, 1.1)
ALERT = Meaning(
    "alert",
    "Warning",
    "interface",
    "status/dialog-warning",
    "amber",
    solid=fill(body=_WARN, line=_WARN, cut=_BANG, hole=_POINT),
    duotone=duo(_WARN_LINE),
    flat=fill(body=_WARN, soft=_WARN, line=_BANG, detail=_POINT),
    aliases=("triangle-alert", "warning", "alert-triangle"),
)

_HOUSE = "M6 19V10.7L12 5.2L18 10.7V19Z"
_HOUSE_DOOR = "M10 21V15.5A2 2 0 0 1 14 15.5V21Z"
HOUSE = Meaning(
    "house",
    "Home",
    "buildings",
    "actions/go-home",
    "blue",
    solid=fill(body=_HOUSE, line=_HOUSE, hole=_HOUSE_DOOR),
    duotone=duo("M5.5 19.5V10.5L12 4.5L18.5 10.5V19.5Z"),
    flat=fill(body=_HOUSE, soft=_HOUSE, detail="M10 20V15.5A2 2 0 0 1 14 15.5V20Z"),
    aliases=("home",),
)

_ALMOND = "M4 12C6 8.6 8.8 6.6 12 6.6C15.2 6.6 18 8.6 20 12C18 15.4 15.2 17.4 12 17.4C8.8 17.4 6 15.4 4 12Z"
_ALMOND_LINE = "M3.5 12C5.5 8.2 8.5 6 12 6C15.5 6 18.5 8.2 20.5 12C18.5 15.8 15.5 18 12 18C8.5 18 5.5 15.8 3.5 12Z"
_IRIS = circ(12, 12, 3.5)
_PUPIL = circ(12, 12, 1.25)
EYE = Meaning(
    "eye",
    "Show",
    "accessibility",
    "actions/view-reveal",
    "violet",
    solid=fill(body=_ALMOND, line=_ALMOND, cut=circ(12, 12, 2.75)),
    duotone=duo(_ALMOND_LINE),
    flat=fill(body=_ALMOND, soft=_ALMOND, detail=_IRIS, hole=_PUPIL),
    aliases=("view", "reveal", "visible"),
)
_SLASH = "M5 19L19 5"
_SLASH_GAP = "M3.6 17.6L17.6 3.6"
EYE_OFF = Meaning(
    "eye-off",
    "Hide",
    "accessibility",
    "actions/view-conceal",
    "violet",
    solid=fill(body=_ALMOND, line=(_ALMOND, _SLASH), cut=(circ(12, 12, 2.75), _SLASH_GAP)),
    duotone=duo(_ALMOND_LINE),
    flat=fill(body=_ALMOND, soft=_ALMOND, detail=_IRIS, line=_SLASH, cut=_SLASH_GAP, hole=_PUPIL),
    aliases=("hide", "conceal", "hidden"),
)

BATCH: tuple[Meaning, ...] = (
    ACTIVITY,
    ARROW_LEFT_RIGHT,
    AUDIO_LINES,
    BANKNOTE,
    FEATHER,
    FILES,
    LIGHTBULB,
    LIST_CHECKS,
    MONITOR_SMARTPHONE,
    SEARCH_CHECK,
    STORE,
    BUILDING,
    THUMBS_UP,
    THUMBS_DOWN,
    WRENCH,
    HELMET,
    MONITOR,
    SEND,
    REFRESH,
    SHIELD_CHECK,
    ALERT,
    HOUSE,
    EYE,
    EYE_OFF,
)
