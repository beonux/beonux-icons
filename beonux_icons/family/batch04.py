"""Batch 4 of the web family: the meanings the static-site themes asked
for (audio, accounting, open source and academic).

Five are new Symbols (``glyphs.symbols_family``): ticket, vinyl,
receipt, currency-gbp and pencil. Play, pause, calculator and package
were in the catalogue. Desktop and shield are already meanings
(``monitor`` answers ``desktop``; ``shield`` came in batch 2), so they
gain aliases, not drawings (AGENTS.md rule 7). The solid, duotone and
flat siblings follow batch 1's rules (``family.batch01``,
docs/STYLES.md).
"""

from __future__ import annotations

from ..glyphs import symbols_family as F
from ..glyphs.actions_comm import PLAY as _PLAY
from ..glyphs.base import arc, circ, poly, rect
from .model import Meaning, duo, fill

# --- media ---------------------------------------------------------------------------------
_PLAY_HIGH = poly(8, 5, 19.5, 12, 8, 12, closed=True)
_PLAY_LOW = poly(8, 12, 19.5, 12, 8, 19, closed=True)
PLAY = Meaning(
    "play",
    "Play",
    "media",
    "actions/media-playback-start",
    "purple",
    solid=fill(body=_PLAY, line=_PLAY),
    duotone=duo(_PLAY),
    flat=fill(body=_PLAY_HIGH, soft=_PLAY_HIGH, detail=_PLAY_LOW, line=_PLAY_LOW),
    aliases=("play-button", "media-play", "start", "listen"),
)

_BARS = (rect(5, 4, 6, 16, 1.6), rect(13, 4, 6, 16, 1.6))
PAUSE = Meaning(
    "pause",
    "Pause",
    "media",
    "actions/media-playback-pause",
    "purple",
    solid=fill(body=_BARS),
    duotone=duo((rect(6, 5, 4, 14, 1.2), rect(14, 5, 4, 14, 1.2))),
    flat=fill(body=_BARS[0], detail=_BARS[1]),
    aliases=("pause-button", "media-pause", "hold"),
)

_RECORD = circ(12, 12, 9)
_LABEL = circ(12, 12, 3.25)
_SPINDLE = circ(12, 12, 1)
_GROOVES = (arc(12, 12, 6.5, 205, 245), arc(12, 12, 6.5, 25, 65))
VINYL = Meaning(
    "vinyl",
    "Vinyl record",
    "media",
    "actions/vinyl",
    "purple",
    solid=fill(
        body=_RECORD,
        cut=(circ(12, 12, 4.25), *_GROOVES),
        hole=_SPINDLE,
        small=fill(body=_RECORD, cut=circ(12, 12, 4.25), hole=_SPINDLE),
    ),
    duotone=duo(circ(12, 12, 8)),
    flat=fill(
        body=_RECORD,
        detail=_LABEL,
        line=_GROOVES,
        hole=_SPINDLE,
        small=fill(body=_RECORD, detail=_LABEL, hole=_SPINDLE),
    ),
    aliases=("vinyl-record", "music-record", "record-vinyl", "album", "lp"),
)

_STUB = tuple(circ(15, y, 1) for y in (8.5, 12, 15.5))
_TICKET = F.TICKET_OUTLINE
_TICKET_STUB = "M15 5H19A2 2 0 0 1 21 7V10.25A1.75 1.75 0 0 0 21 13.75V17A2 2 0 0 1 19 19H15Z"
TICKET = Meaning(
    "ticket",
    "Ticket",
    "events",
    "actions/ticket",
    "coral",
    solid=fill(body=_TICKET, hole=_STUB, small=fill(body=_TICKET, cut="M15 9V15")),
    duotone=duo(_TICKET),
    flat=fill(body=_TICKET, detail=_TICKET_STUB, hole=_STUB, small=fill(body=_TICKET, detail=_TICKET_STUB)),
    aliases=("tickets", "admission", "event-ticket", "pass"),
)

# --- money and accounting ---------------------------------------------------------------------
_CASE = rect(5, 3, 14, 18, 2.5)
_SCREEN = rect(8, 5.5, 8, 4, 1)
_KEYS = tuple(circ(x, y, 1) for y in (13, 16.5) for x in (9, 12, 15))
CALCULATOR = Meaning(
    "calculator",
    "Calculator",
    "finance",
    "apps/accessories-calculator",
    "lime",
    solid=fill(
        body=_CASE, hole=(_SCREEN, *_KEYS), small=fill(body=_CASE, hole=_SCREEN, cut=("M9 13H15", "M9 16.5H15"))
    ),
    duotone=duo(rect(8.5, 6, 7, 3.5, 1)),
    flat=fill(
        body=_CASE,
        detail=(_SCREEN, *_KEYS),
        small=fill(body=_CASE, detail=_SCREEN, line=("M9 13H15", "M9 16.5H15")),
    ),
    aliases=("calculate", "maths", "sum", "accounting"),
)

_SLIP = F.RECEIPT_SLIP
_ITEMS = ("M9 8H15", "M9 11.5H15", "M9 15H12.5")
_ITEMS_SMALL = ("M9 7.5H15", "M9 12.5H13")  # 3 units apart: the solid cuts stay apart at 16 px
RECEIPT = Meaning(
    "receipt",
    "Receipt",
    "finance",
    "actions/receipt",
    "green",
    solid=fill(body=_SLIP, line=_SLIP, cut=_ITEMS, small=fill(body=_SLIP, line=_SLIP, cut=_ITEMS_SMALL)),
    duotone=duo(_SLIP),
    flat=fill(body=_SLIP, soft=_SLIP, line=_ITEMS, small=fill(body=_SLIP, soft=_SLIP, line=_ITEMS_SMALL)),
    aliases=("invoice", "sales-receipt", "till-receipt", "expense"),
)

CURRENCY_GBP = Meaning(
    "currency-gbp",
    "Pound sterling",
    "finance",
    "actions/currency-gbp",
    "green",
    solid=fill(line=(F.POUND_STEM, F.POUND_BAR)),
    duotone=duo(circ(12, 12.5, 6)),  # the coin behind the sign
    flat=fill(soft=F.POUND_STEM, line=F.POUND_BAR),
    aliases=("pound", "pound-sterling", "gbp", "sterling", "currency-pound"),
)

# --- software and writing ----------------------------------------------------------------------
_HEX = poly(12, 3.5, 19.5, 7.5, 19.5, 16.5, 12, 20.5, 4.5, 16.5, 4.5, 7.5, closed=True)
_RIGHT_FACE = poly(12, 11.5, 19.5, 7.5, 19.5, 16.5, 12, 20.5, closed=True)
_EDGES = (poly(3.5, 7, 12, 11.5, 20.5, 7), "M12 11.5V21.5")
_TAPE = "M8.2 5.5L15.8 9.6"
PACKAGE = Meaning(
    "package",
    "Package",
    "development",
    "apps/system-software-package-manager",
    "amber",
    solid=fill(body=_HEX, line=_HEX, cut=_EDGES),
    duotone=duo(poly(12, 3.5, 19.5, 7.5, 12, 11.5, 4.5, 7.5, closed=True)),
    flat=fill(
        body=_HEX, soft=_HEX, detail=_RIGHT_FACE, line=_TAPE, small=fill(body=_HEX, soft=_HEX, detail=_RIGHT_FACE)
    ),
    aliases=("box", "package-open", "parcel", "release", "module"),
)

_PENCIL = F.PENCIL_BODY
_POINT = poly(4.5, 15.5, 8.5, 19.5, 4, 20, closed=True)
_BAND = "M14 6L18 10"
PENCIL = Meaning(
    "pencil",
    "Edit",
    "editing",
    "actions/pencil",
    "violet",
    solid=fill(body=_PENCIL, line=_PENCIL, cut=("M3.8 14.8L9.2 20.2", "M13.3 5.3L18.7 10.7")),
    duotone=duo(poly(14, 6, 18, 10, 8.5, 19.5, 4.5, 15.5, closed=True)),
    flat=fill(body=_PENCIL, soft=_PENCIL, detail=_POINT, line=_BAND),
    aliases=("edit", "pen", "write", "compose", "pencil-line"),
)

BATCH: tuple[Meaning, ...] = (
    PLAY,
    PAUSE,
    VINYL,
    TICKET,
    CALCULATOR,
    RECEIPT,
    CURRENCY_GBP,
    PACKAGE,
    PENCIL,
)
