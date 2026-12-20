"""Batch 3 of the web family: the meanings the site redesigns reported
missing, in their priority order (shield, globe, bank, file text and
processor came in batch 2).

Fifteen are new Symbols (``glyphs.symbols_family``); the rest were in
the catalogue. The solid, duotone and flat siblings follow batch 1's
rules (``family.batch01``, docs/STYLES.md).
"""

from __future__ import annotations

from ..glyphs import symbols_family as F
from ..glyphs.actions_kit import head
from ..glyphs.base import circ, poly, rect
from .model import Meaning, duo, fill

# --- energy, money and work -------------------------------------------------------------
_BOLT = F.BOLT.fill[0]
_BOLT_HIGH = poly(14, 3.5, 6, 13, 11.5, 13, 12.5, 11, closed=True)
_BOLT_LOW = poly(12.5, 11, 18, 11, 10, 20.5, 11.5, 13, closed=True)
ZAP = Meaning(
    "zap",
    "Instant",
    "energy",
    "actions/zap",
    "amber",
    solid=fill(body=_BOLT, line=_BOLT),
    duotone=duo(_BOLT),
    flat=fill(body=_BOLT_HIGH, soft=_BOLT_HIGH, detail=_BOLT_LOW, line=_BOLT_LOW),
    aliases=("lightning", "bolt", "instant", "flash"),
)

_GOING = ("M13.5 4.5H15.5A4 4 0 0 1 19.5 8.5V10.5", head(19.5, 10.5, 90, 2.5))
_COMING = ("M10.5 19.5H8.5A4 4 0 0 1 4.5 15.5V13.5", head(4.5, 13.5, 270, 2.5))
CURRENCY_EXCHANGE = Meaning(
    "currency-exchange",
    "Currency exchange",
    "finance",
    "actions/currency-exchange",
    "green",
    solid=fill(body=(circ(8, 8, 4), circ(16, 16, 4)), line=_GOING + _COMING),
    duotone=duo((circ(8, 8, 3.5), circ(16, 16, 3.5))),
    flat=fill(body=circ(8, 8, 4), soft=_GOING, detail=circ(16, 16, 4), line=_COMING),
    aliases=("foreign-exchange", "convert-currency", "fx"),
)

_HOOK = ("M15 8V14.5A5 5 0 0 1 5 14.5V12", head(5, 12, 270, 2.5))
WEBHOOK = Meaning(
    "webhook",
    "Webhook",
    "development",
    "actions/webhook",
    "violet",
    solid=fill(body=circ(15, 5.75, 2.75), line=_HOOK),
    duotone=duo((circ(15, 5.75, 2.25), "M15 14.5A5 5 0 0 1 5 14.5Z")),
    flat=fill(body=circ(15, 5.75, 2.75), line=_HOOK),
    aliases=("callback", "hook"),
)

_CASE = rect(3, 7, 18, 13, 2.5)
_CASE_TONE = rect(3.5, 7.5, 17, 12, 2.5)
_GRIP = "M9 7V6A1.5 1.5 0 0 1 10.5 4.5H13.5A1.5 1.5 0 0 1 15 6V7"
_CLASP = rect(10.5, 11.5, 3, 3, 0.75)
BRIEFCASE = Meaning(
    "briefcase",
    "Work",
    "account",
    "actions/briefcase",
    "coral",
    solid=fill(body=_CASE, line=_GRIP, cut=("M5 13H8.5", "M15.5 13H19"), hole=_CLASP),
    duotone=duo(_CASE_TONE),
    flat=fill(body=_CASE, line=(_GRIP, "M5 13H9", "M15 13H19"), detail=_CLASP),
    aliases=("briefcase-business", "work", "job", "portfolio"),
)

_FACTORY = F.FACTORY.fill[0]
_WORKS = "M3.5 20.5V12L8 9V12L12.5 9V12H15.5V20.5Z"
_STACK = "M15.5 4.5A1 1 0 0 1 16.5 3.5H19.5A1 1 0 0 1 20.5 4.5V20.5H15.5Z"
_LIT = (rect(6.5, 15, 2, 2, 0.4), rect(10.5, 15, 2, 2, 0.4), rect(15, 15, 2, 2, 0.4))
FACTORY = Meaning(
    "factory",
    "Factory",
    "buildings",
    "actions/factory",
    "neutral-mid",
    solid=fill(body=_FACTORY, line=_FACTORY, hole=_LIT),
    duotone=duo(_FACTORY),
    flat=fill(body=_WORKS, soft=_WORKS, detail=_STACK, line=_STACK, hole=_LIT),
    aliases=("industry", "manufacturing", "plant"),
)

_BAG = "M5 8.5H19L18 18.6C17.9 19.7 17 20.5 15.9 20.5H8.1C7 20.5 6.1 19.7 6 18.6Z"
SHOPPING_BAG = Meaning(
    "shopping-bag",
    "Shopping bag",
    "shopping",
    "apps/system-software-install",
    "coral",
    solid=fill(body=_BAG, line=(_BAG, "M9 8.5V7A3 3 0 0 1 15 7V8.5"), hole=(circ(9, 11.5, 1), circ(15, 11.5, 1))),
    duotone=duo(_BAG),
    flat=fill(body=_BAG, soft=_BAG, line="M9 11V7A3 3 0 0 1 15 7V11"),
    aliases=("bag", "purchase", "checkout-bag"),
)

_CLASPED = F.HANDSHAKE.fill[0]
# the gripping hand as a shape: arm, palm and the thumb laid over the other hand
_GRIPPING = "M20.5 9.5L16.5 8.2L13.5 8.6L10.2 11.4A1.4 1.4 0 0 0 12.1 13.4L14.2 11.8L17.5 15L20.5 14.5Z"
_KNUCKLES = ("M13.2 9.6L11 11.5", "M14.6 12.6L16.6 14.6")  # where one hand meets the other
HANDSHAKE = Meaning(
    "handshake",
    "Partnership",
    "social",
    "actions/handshake",
    "teal",
    solid=fill(body=(_CLASPED, _GRIPPING), cut=_KNUCKLES),
    duotone=duo(_CLASPED),
    flat=fill(body=_CLASPED, detail=_GRIPPING, cut=_KNUCKLES),
    aliases=("agreement", "deal", "partnership"),
)

# --- charts and science ---------------------------------------------------------------------
_PIE, _SLICE = F.CHART_PIE.fill
CHART_PIE = Meaning(
    "chart-pie",
    "Pie chart",
    "charts",
    "actions/chart-pie",
    "lime",
    solid=fill(body=(_PIE, _SLICE)),
    duotone=duo(_SLICE),
    flat=fill(body=_PIE, detail=_SLICE),
    aliases=("pie-chart", "allocation", "breakdown"),
)

_FLASK = "M10 4V9.2L5.1 17.8C4.4 19 5.3 20.5 6.7 20.5H17.3C18.7 20.5 19.6 19 18.9 17.8L14 9.2V4Z"
_LIQUID = "M6.7 15H17.3L18.9 17.8C19.6 19 18.7 20.5 17.3 20.5H6.7C5.3 20.5 4.4 19 5.1 17.8Z"
_BUBBLE = circ(11, 18, 0.9)
FLASK = Meaning(
    "flask",
    "Lab",
    "science",
    "categories/applications-science",
    "lime",
    solid=fill(
        body=_FLASK,
        line=(_FLASK, "M8.5 4H15.5"),
        cut="M8.5 15H15.5",
        hole=_BUBBLE,
        small=fill(body=_FLASK, line=(_FLASK, "M8.5 4H15.5"), cut="M8.5 15H15.5"),
    ),
    duotone=duo(_LIQUID),
    flat=fill(
        body=_FLASK,
        soft=(_FLASK, "M8.5 4H15.5"),
        detail=_LIQUID,
        hole=_BUBBLE,
        small=fill(body=_FLASK, soft=(_FLASK, "M8.5 4H15.5"), detail=_LIQUID),
    ),
    aliases=("flask-conical", "sandbox", "experiment", "science"),
)

_LEAF = F.LEAF.fill[0]
_VEINS = ("M12 12.5L14.8 10", "M12 15.5L9.2 13")
LEAF = Meaning(
    "leaf",
    "Leaf",
    "nature",
    "actions/leaf",
    "lime",
    solid=fill(
        body=_LEAF,
        line=(_LEAF, "M12 18V20.5"),
        cut=("M12 7.5V18", "M12 12.5L15 9.8", "M12 15.5L9 12.8"),
        small=fill(body=_LEAF, line=(_LEAF, "M12 18V20.5"), cut="M12 7.5V18"),
    ),
    duotone=duo(_LEAF),
    flat=fill(body=_LEAF, soft=_LEAF, line=("M12 8.5V20.5", *_VEINS)),
    aliases=("eco", "sustainability", "nature", "green"),
)

_BOOK = "M12 6.5C10 5 7.2 4.6 4 5.3V18.3C7.2 17.6 10 18 12 19.5C14 18 16.8 17.6 20 18.3V5.3C16.8 4.6 14 5 12 6.5Z"
_RECTO = "M12 6.5C14 5 16.8 4.6 20 5.3V18.3C16.8 17.6 14 18 12 19.5Z"
BOOK = Meaning(
    "book",
    "Book",
    "education",
    "apps/gnome-books",
    "lime",
    solid=fill(body=_BOOK, line=_BOOK, cut="M12 7.5V18.5"),
    duotone=duo(_BOOK),
    flat=fill(body=_BOOK, soft=_BOOK, detail=_RECTO),
    aliases=("book-open", "reading", "manual", "documentation", "books", "library", "read"),
)

# --- health --------------------------------------------------------------------------------
_PLUS = F.MEDICAL_CROSS.fill[0]
_UPRIGHT = rect(9, 3.5, 6, 17, 1)
_ACROSS = rect(3.5, 9, 17, 6, 1)
MEDICAL_CROSS = Meaning(
    "medical-cross",
    "Medical",
    "health",
    "actions/medical-cross",
    "green",
    solid=fill(body=_PLUS, line=_PLUS),
    duotone=duo(_PLUS),
    flat=fill(body=_UPRIGHT, soft=_UPRIGHT, detail=_ACROSS, line=_ACROSS),
    aliases=("medical", "health", "healthcare", "cross"),
)

_KIT_GRIP = "M9 7V6C9 5.2 9.7 4.5 10.5 4.5H13.5C14.3 4.5 15 5.2 15 6V7"
_AID = "M12 10.5V16.5M9 13.5H15"
FIRST_AID = Meaning(
    "first-aid",
    "First aid",
    "health",
    "apps/beonux-recovery",
    "green",
    solid=fill(body=_CASE, line=_KIT_GRIP, cut=_AID),
    duotone=duo(_CASE_TONE),
    flat=fill(body=_CASE, line=(_KIT_GRIP, _AID)),
    aliases=("first-aid-kit", "medical-kit", "briefcase-medical", "emergency"),
)

# --- sport and play -----------------------------------------------------------------------
_CUP = "M7.5 4.5H16.5V9.5A4.5 4.5 0 0 1 7.5 9.5Z"
_EARS = ("M7.5 6H5.8A1.8 1.8 0 0 0 5.6 9.6L7.8 10.6", "M16.5 6H18.2A1.8 1.8 0 0 1 18.4 9.6L16.2 10.6")
_PLINTH = "M8.5 19.5A2 2 0 0 1 10.5 17.5H13.5A2 2 0 0 1 15.5 19.5Z"
_STARS = tuple(circ(x, 8, 0.8) for x in (9.4, 12, 14.6))
TROPHY = Meaning(
    "trophy",
    "Trophy",
    "sport",
    "status/trophy-gold",
    "amber",
    solid=fill(body=(_CUP, _PLINTH), line=(*_EARS, "M12 14V17.5", _PLINTH), hole=_STARS),
    duotone=duo(_CUP),
    flat=fill(body=_CUP, soft=_EARS, detail=(_PLINTH, *_STARS), line=("M12 14V17.5", _PLINTH)),
    aliases=("award", "prize", "medal", "winner"),
)

_PEA = circ(9.5, 14, 1.5)
_WHISTLE = F.WHISTLE.fill[0]
WHISTLE = Meaning(
    "whistle",
    "Whistle",
    "sport",
    "actions/whistle",
    "teal",
    solid=fill(body=_WHISTLE, line=_WHISTLE, cut="M13 7V10", hole=_PEA),
    duotone=duo(_WHISTLE),
    flat=fill(body=_WHISTLE, soft=_WHISTLE, detail=_PEA, cut="M13 7V10"),
    aliases=("referee", "coach"),
)

_DIAL = circ(12, 13.5, 7.5)
_CROWN = ("M10 3.5H14", "M12 3.5V6.5")
_PUSHER = "M17.4 7.2L18.6 6"
_SWEEP = "M12 13.5L14.6 10.9"
STOPWATCH = Meaning(
    "stopwatch",
    "Stopwatch",
    "time",
    "apps/hamster",
    "amber",
    solid=fill(body=_DIAL, line=(*_CROWN, _PUSHER), cut=_SWEEP, small=fill(body=_DIAL, line=_CROWN, cut=_SWEEP)),
    duotone=duo(circ(12, 13.5, 7)),
    flat=fill(body=_DIAL, line=(*_CROWN, _PUSHER, _SWEEP), small=fill(body=_DIAL, line=(*_CROWN, _SWEEP))),
    aliases=("timer", "lap-time", "chronometer"),
)

_WHEELS = (circ(6.5, 16, 3.5), circ(17.5, 16, 3.5))
_FRAME = F.BICYCLE.line[2:]
_FRAME_SMALL = F.BICYCLE.small.line[2]
# solid: the frame as one zigzag with saddle and bar, its two triangles filled,
# so no sliver of a gap is left between frame and wheels at 2 units
_FRAME_SOLID = ("M6.5 16L9.5 9.5L11.5 16L15 9.5L17.5 16", "M9.5 9.5V7.5H8", "M15 9.5L14.5 7H17")
_TRIANGLES = (poly(6.5, 16, 9.5, 9.5, 11.5, 16, closed=True), poly(11.5, 16, 15, 9.5, 17.5, 16, closed=True))
_HUBS = (circ(6.5, 16, 1), circ(17.5, 16, 1))
BICYCLE = Meaning(
    "bicycle",
    "Bicycle",
    "sport",
    "actions/bicycle",
    "teal",
    solid=fill(
        body=(*_HUBS, *_TRIANGLES),
        line=(*_WHEELS, *_FRAME_SOLID),
        small=fill(body=(*_HUBS, *_TRIANGLES), line=(*_WHEELS, _FRAME_SOLID[0])),
    ),
    duotone=duo(_WHEELS),
    flat=fill(soft=_WHEELS, line=_FRAME, small=fill(soft=_WHEELS, line=_FRAME_SMALL)),
    aliases=("bike", "cycling"),
)

_ARMS = poly(8, 10.5, 10.5, 8.5, 14, 8.5, 16.5, 11.5)
_TORSO = "M14 8.5L11.5 14"
_LEAD = poly(11.5, 14, 14.5, 16.5, 13.5, 20.5)
_TRAIL = poly(11.5, 14, 9.5, 17.5, 5.5, 17.5)
RUNNER = Meaning(
    "runner",
    "Running",
    "sport",
    "actions/runner",
    "teal",
    solid=fill(body=circ(14.75, 5, 2.25), line=(_ARMS, _TORSO, _LEAD, _TRAIL)),
    duotone=duo(circ(14.75, 5, 1.75)),
    flat=fill(soft=(_ARMS, _TRAIL), detail=circ(14.75, 5, 2.25), line=(_TORSO, _LEAD)),
    aliases=("running", "person-running", "jogging", "athletics"),
)

_FIST = F.BOXING_GLOVE.fill[0]
_GLOVE_CUFF = F.BOXING_GLOVE.fill[1]
_THUMB = "M8.5 9.5H7.5A3 3 0 0 0 7.5 15.5H8.5Z"
BOXING_GLOVE = Meaning(
    "boxing-glove",
    "Boxing",
    "sport",
    "actions/boxing-glove",
    "coral",
    solid=fill(body=(_FIST, _GLOVE_CUFF, _THUMB), cut="M8.5 10.5V14.5"),
    duotone=duo(_FIST),
    flat=fill(body=_FIST, detail=(_GLOVE_CUFF, _THUMB), line=F.BOXING_GLOVE.line[0]),
    aliases=("boxing", "glove", "fight"),
)

_PIPS = tuple(circ(x, y, 1.5) for x, y in ((8.5, 8.5), (15.5, 8.5), (12, 12), (8.5, 15.5), (15.5, 15.5)))
DICE = Meaning(
    "dice",
    "Dice",
    "gaming",
    "actions/dice",
    "coral",
    solid=fill(body=rect(3.5, 3.5, 17, 17, 3), hole=_PIPS),
    duotone=duo(rect(4, 4, 16, 16, 3)),
    flat=fill(body=rect(3.5, 3.5, 17, 17, 3), detail=_PIPS),
    aliases=("die", "dice-5", "random", "chance"),
)

# --- people --------------------------------------------------------------------------------
_HEAD = circ(9.5, 9, 3.25)
_SHOULDERS = "M3 19.5C3 15.8 6 13.25 9.5 13.25C13 13.25 16 15.8 16 19.5A1 1 0 0 1 15 20.5H4A1 1 0 0 1 3 19.5Z"
_BEHIND = ("M14.8 6.3A3 3 0 1 1 15.4 11.8", "M17.4 13.8C19.3 14.6 20.5 16.7 20.5 19.5")
USERS = Meaning(
    "users",
    "Team",
    "account",
    "apps/system-users",
    "coral",
    solid=fill(body=(_HEAD, _SHOULDERS), line=_BEHIND),
    duotone=duo((circ(9.5, 9, 3), "M3.5 19.5C3.5 16 6.2 13.5 9.5 13.5C12.8 13.5 15.5 16 15.5 19.5Z")),
    flat=fill(body=(_HEAD, _SHOULDERS), line=_BEHIND),
    aliases=("group", "team", "people", "users-round"),
)

# --- devices and connectivity ------------------------------------------------------------------
_WAVES = ("M4 9.5C8.5 5.5 15.5 5.5 20 9.5", "M7 12.8C9.8 10.2 14.2 10.2 17 12.8", "M10 16C11.2 15 12.8 15 14 16")
WIFI = Meaning(
    "wifi",
    "Wi-Fi",
    "connectivity",
    "status/network-wireless",
    "teal",
    solid=fill(body=circ(12, 18.6, 1.25), line=_WAVES),
    duotone=duo("M4 9.5C8.5 5.5 15.5 5.5 20 9.5L12 18.6Z"),
    flat=fill(soft=_WAVES[:2], line=_WAVES[2], detail=circ(12, 18.6, 1.25)),
    aliases=("wireless", "wi-fi", "network-wireless", "signal"),
)

_UNITS = (rect(4, 4, 16, 7, 1.8), rect(4, 13, 16, 7, 1.8))
_SLOTS = ("M7.5 7.5H11.5", "M7.5 16.5H11.5")
_LEDS = (circ(16.5, 7.5, 1), circ(16.5, 16.5, 1))
SERVER = Meaning(
    "server",
    "Server",
    "development",
    "places/network-server",
    "neutral-mid",
    solid=fill(body=_UNITS, cut=_SLOTS, hole=_LEDS),
    duotone=duo(_UNITS),
    flat=fill(body=_UNITS, line=_SLOTS, detail=_LEDS),
    aliases=("hosting", "rack", "servers"),
)

# --- files -----------------------------------------------------------------------------------
_FOLDERS = F.FOLDER_TREE.fill
_BRANCHES = F.FOLDER_TREE.line
_TREE_SMALL = F.FOLDER_TREE.small
FOLDER_TREE = Meaning(
    "folder-tree",
    "Folder tree",
    "files",
    "actions/folder-tree",
    "blue",
    solid=fill(body=_FOLDERS, line=_BRANCHES, small=fill(body=_TREE_SMALL.fill, line=_TREE_SMALL.line)),
    duotone=duo(_FOLDERS, small=duo(_TREE_SMALL.fill)),
    flat=fill(body=_FOLDERS, line=_BRANCHES, small=fill(body=_TREE_SMALL.fill, line=_TREE_SMALL.line)),
    aliases=("file-tree", "directory-tree", "hierarchy"),
)

BATCH: tuple[Meaning, ...] = (
    ZAP,
    CURRENCY_EXCHANGE,
    WEBHOOK,
    FLASK,
    BRIEFCASE,
    MEDICAL_CROSS,
    FACTORY,
    SHOPPING_BAG,
    HANDSHAKE,
    CHART_PIE,
    LEAF,
    TROPHY,
    USERS,
    WHISTLE,
    FIRST_AID,
    STOPWATCH,
    BICYCLE,
    RUNNER,
    BOXING_GLOVE,
    DICE,
    WIFI,
    SERVER,
    FOLDER_TREE,
    BOOK,
)
