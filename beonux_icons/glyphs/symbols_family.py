"""Symbols for the web icon family: the P0 meanings beonux did not draw yet.

Each is one idea on the 24-unit grid (Design Guidelines 0.0.4, Icons,
"Drawing glyphs", p. 35, and "Symbols", p. 37): keylines of a 20 circle,
18 square, 16 x 20 portrait or 20 x 16 landscape, the shield's weight,
at most 12 strokes, round caps and joins, no text, no fills but small
dots. These are the canonical line drawings; the solid, duotone and flat
siblings are drawn by hand in ``beonux_icons.family`` (docs/STYLES.md).

Metaphors are beonux's own. Reference icon sets gave names only.
"""

from __future__ import annotations

import math

from .actions_kit import LENS, flip, head
from .base import _number, arc, circ, drawn, poly, rect

# --- signals -------------------------------------------------------------------
# Activity: a pulse trace that ends in the live point (the reading now).
ACTIVITY = drawn(
    line=poly(3.5, 12, 6.5, 12, 8.5, 7.5, 12, 17.5, 14.5, 9.5, 16, 12, 17, 12),
    dot=circ(19.5, 12, 1.4),
)
# Audio lines: five bars of an uneven waveform, the loudest in the middle.
AUDIO_LINES = drawn(line=("M4 10.5V13.5", "M8 7V17", "M12 4V20", "M16 8V16", "M20 10V14"))
# Transfer: two opposed arrows, one going and one coming back.
ARROW_LEFT_RIGHT = drawn(
    line=("M4.5 8H19.5", head(19.5, 8, 0, 3), "M19.5 16H4.5", head(4.5, 16, 180, 3)),
)

# --- money and places ------------------------------------------------------------
# Banknote: a note on the landscape keyline, its round medallion and two dots.
BANKNOTE = drawn(
    fill=rect(3, 6, 18, 12, 2),
    line=circ(12, 12, 2.75),
    dot=(circ(6.75, 12, 1), circ(17.25, 12, 1)),
)
# Store: a shop front: a scalloped awning over an open front and its door.
_SCALLOP = 17 / 6
STORE = drawn(
    fill=(
        f"M3.5 9L5 4.5H19L20.5 9A{_number(_SCALLOP)} {_number(_SCALLOP)} 0 0 1 14.83 9"
        f"A{_number(_SCALLOP)} {_number(_SCALLOP)} 0 0 1 9.17 9A{_number(_SCALLOP)} {_number(_SCALLOP)} 0 0 1 3.5 9Z",
    ),
    line=("M5 12V20.5H19V12", "M10 20.5V16.5A2 2 0 0 1 14 16.5V20.5"),
)
# Building: an office tower with its annex on a ground line, windows as dots.
BUILDING = drawn(
    line=(
        "M6 20.5V5.5A2 2 0 0 1 8 3.5H13A2 2 0 0 1 15 5.5V20.5",
        "M15 9.5H17.5A2 2 0 0 1 19.5 11.5V20.5",
        "M3.5 20.5H20.5",
        "M9.5 20.5V17.5H11.5V20.5",
    ),
    dot=tuple(circ(x, y, 0.9) for y in (7.5, 11, 14.5) for x in (9, 12)),
)

# --- documents and lists -----------------------------------------------------------
# Files: a page with its folded corner in front of a second page.
FILES = drawn(
    fill="M10 7H15L19 11V18.5A2 2 0 0 1 17 20.5H10A2 2 0 0 1 8 18.5V9A2 2 0 0 1 10 7Z",
    line=("M5 16.5V5.5A2 2 0 0 1 7 3.5H13", poly(15, 7, 15, 11, 19, 11)),
)
# List checks: two ticked rows and one still open, each with its line.
LIST_CHECKS = drawn(
    line=(
        poly(3.5, 6.5, 5, 8, 7.5, 5),
        poly(3.5, 12.5, 5, 14, 7.5, 11),
        "M10.5 6.5H20.5",
        "M10.5 12.5H20.5",
        "M10.5 18.5H20.5",
    ),
    dot=circ(5.5, 18.5, 1.2),
)
# Search check: the search lens with a tick inside (reviewed, verified).
SEARCH_CHECK = drawn(fill=LENS[0], line=(LENS[1], poly(8.2, 10.6, 9.9, 12.3, 12.9, 9.1)))

# --- devices -------------------------------------------------------------------------
# Monitor and phone: one layout on two screens (responsive).
MONITOR_SMARTPHONE = drawn(
    fill=rect(14, 9, 7, 11.5, 1.75),
    line=(
        "M11.5 15H5A2 2 0 0 1 3 13V6A2 2 0 0 1 5 4H15A2 2 0 0 1 17 6V6.5",
        "M8 15V18.5",
        "M5.5 18.5H11",
    ),
    dot=circ(17.5, 17.6, 0.9),
)

# --- ideas and craft -------------------------------------------------------------------
# Lightbulb: a bulb on its neck and cap, with a highlight (an idea).
LIGHTBULB = drawn(
    fill="M9.2 16C9.2 13.6 6 12.3 6 9A6 6 0 0 1 18 9C18 12.3 14.8 13.6 14.8 16Z",
    line=("M9.5 18.5H14.5", "M10.5 20.5H13.5", "M9.3 8.2A3 3 0 0 1 11.6 6"),
)
# Feather: a quill's vane on its shaft, one barb parted (light, writing).
FEATHER = drawn(
    fill="M19.5 4.5C12.5 4.5 7.5 9 7.5 16.5C15 16.5 19.5 11.5 19.5 4.5Z",
    line=("M4 20L14.5 9.5", "M10.5 13.5H15.5"),
)


def wrench(grow: float = 0) -> str:
    """A spanner: a round head with an open jaw, its handle running down-left.
    `grow` widens the outline (the solid and flat siblings fill to the edge)."""
    cx, cy, depth = 15.5, 8.5, 0.6
    big, half, slot = 4.75 + grow, 1.6 + grow, 1.55 - grow / 2
    ux, uy = -math.sqrt(0.5), math.sqrt(0.5)  # down-left, along the handle
    px, py = math.sqrt(0.5), math.sqrt(0.5)  # across the handle
    reach = 12.5  # head centre to the handle's end centre

    def at(across: float, along: float) -> str:
        return f"{_number(cx + px * across + ux * along)} {_number(cy + py * across + uy * along)}"

    t = math.sqrt(big**2 - half**2)
    s = math.sqrt(big**2 - slot**2)
    r = _number(big)
    return (
        f"M{at(half, t)}L{at(half, reach)}A{_number(half)} {_number(half)} 0 0 1 {at(-half, reach)}"
        f"L{at(-half, t)}A{r} {r} 0 0 1 {at(-slot, -s)}L{at(-slot, -depth)}"
        f"L{at(slot, -depth)}L{at(slot, -s)}A{r} {r} 0 0 1 {at(half, t)}Z"
    )


# Wrench: a spanner, its jaw open at the top right (configure, repair).
WRENCH = drawn(fill=wrench())

# --- feedback ------------------------------------------------------------------------------
# Thumbs up: a hand raising its thumb above a cuff (approve, helpful).
THUMBS_UP = drawn(
    fill=(
        "M8 10.5L11 4.8C11.4 4 12.4 3.8 13 4.4C13.7 5 14 6 13.7 7L13 9.5H18.2A2 2 0 0 1 20.2 11.8"
        "L19.2 18.3A2.6 2.6 0 0 1 16.6 20.5H8Z",
        rect(3.5, 10.5, 4.5, 10, 1.2),
    ),
)
# Thumbs down: the same hand turned over (one drawing, AGENTS.md rule 7).
THUMBS_DOWN = flip(THUMBS_UP, vertical=True)

# --- sport --------------------------------------------------------------------------------
# Helmet: a cycling helmet seen from the side: an aero shell, three vents, the strap.
HELMET = drawn(
    fill="M3.5 14C3.5 9 8 5.5 13.5 5.5C18 5.5 20.5 8.5 20.5 12C20.5 14 19.5 15.5 17.5 15.5H5A1.5 1.5 0 0 1 3.5 14Z",
    line=("M8 9.5L9.5 12.5", "M12.5 8.5L13.5 11.5", "M16.8 9.2L17.3 12.3", "M7 15.5L9 19.5H12"),
)

# --- batch 2: P0 meanings with no drawing yet --------------------------------------------
# File text: a page with its folded corner and three lines of text.
FILE_TEXT = drawn(
    fill="M7 3.5H13.5L18.5 8.5V18.5A2 2 0 0 1 16.5 20.5H7.5A2 2 0 0 1 5.5 18.5V5A1.5 1.5 0 0 1 7 3.5Z",
    line=(poly(13.5, 3.5, 13.5, 8.5, 18.5, 8.5), "M8.5 12H15.5", "M8.5 15H15.5", "M8.5 18H12.5"),
)
# Bank: a pediment over three columns on one step (an institution).
BANK = drawn(
    fill=poly(12, 3.5, 20, 7.5, 4, 7.5, closed=True),
    line=("M7 10.5V16.5M12 10.5V16.5M17 10.5V16.5", "M4 19.5H20"),
)
# Shield: the core shield on its own (protection, before any verdict).
SHIELD = drawn(fill="M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z")

# --- batch 3: the meanings the site redesigns asked for ----------------------------------
# Bolt: a lightning bolt, struck from the top right (instant, power).
BOLT = drawn(fill=poly(14, 3.5, 6, 13, 11.5, 13, 10, 20.5, 18, 11, 12.5, 11, closed=True))
# Bicycle: two wheels and a diamond frame, saddle and bars (cycling).
BICYCLE = drawn(
    line=(
        circ(6.5, 16, 3.5),
        circ(17.5, 16, 3.5),
        poly(6.5, 16, 9.5, 9.5, 11.5, 16, 6.5, 16),
        poly(9.5, 9.5, 15, 9.5, 11.5, 16),
        "M15 9.5L17.5 16",
        "M9.5 9.5V7.5M8 7.5H11",
        "M15 9.5L14.5 7H17",
    ),
    small=drawn(line=(circ(6.5, 16, 3.5), circ(17.5, 16, 3.5), poly(6.5, 16, 9.5, 9.5, 11.5, 16, 15, 9.5, 17.5, 16))),
)
# Currency exchange: two coins changing places, each carried by its own arrow.
CURRENCY_EXCHANGE = drawn(
    fill=(circ(8, 8, 3.5), circ(16, 16, 3.5)),
    line=(
        "M13.5 4.5H15.5A4 4 0 0 1 19.5 8.5V10.5",
        head(19.5, 10.5, 90, 2.5),
        "M10.5 19.5H8.5A4 4 0 0 1 4.5 15.5V13.5",
        head(4.5, 13.5, 270, 2.5),
    ),
)
# Webhook: a hook hung from its source node, its tip an arrow coming back (a callback).
WEBHOOK = drawn(
    fill=circ(15, 5.75, 2.25),
    line=("M15 8V14.5A5 5 0 0 1 5 14.5V12", head(5, 12, 270, 2.5)),
)
# Briefcase: a case with its handle, the seam and the clasp (work, business).
BRIEFCASE = drawn(
    fill=(rect(3.5, 7.5, 17, 12, 2.5), rect(10.5, 11.5, 3, 2.5, 0.75)),
    line=(
        "M9 7.5V6A1.5 1.5 0 0 1 10.5 4.5H13.5A1.5 1.5 0 0 1 15 6V7.5",
        "M3.5 12.75H10.5",
        "M13.5 12.75H20.5",
    ),
)
# Medical cross: the healthcare plus, arms of equal length on the square keyline.
MEDICAL_CROSS = drawn(
    fill="M10 3.5H14A1 1 0 0 1 15 4.5V9H19.5A1 1 0 0 1 20.5 10V14A1 1 0 0 1 19.5 15H15V19.5A1 1 0 0 1 14 20.5"
    "H10A1 1 0 0 1 9 19.5V15H4.5A1 1 0 0 1 3.5 14V10A1 1 0 0 1 4.5 9H9V4.5A1 1 0 0 1 10 3.5Z",
)
# Factory: a sawtooth roof of workshops beside a tall chimney, two windows lit.
FACTORY = drawn(
    fill="M3.5 20.5V12L8 9V12L12.5 9V12H15.5V4.5A1 1 0 0 1 16.5 3.5H19.5A1 1 0 0 1 20.5 4.5V20.5Z",
    dot=(rect(6.5, 15, 2, 2, 0.4), rect(10.5, 15, 2, 2, 0.4), rect(15, 15, 2, 2, 0.4)),
)
# Handshake: two cuffs and the clasp of two hands, fingers interlaced (agreement).
HANDSHAKE = drawn(
    fill="M3.5 10L7.5 8.2L12.5 10.5L16.4 14.3A1.3 1.3 0 0 1 14.6 16.1L13.6 15.2A1.3 1.3 0 0 1 11.8 17L10.8 16.1"
    "A1.3 1.3 0 0 1 9 17.7L3.5 14.5Z",
    line="M20.5 14.5L18 15.5L16.4 14.3M20.5 9.5L16.5 8.2L13.5 8.6L10.2 11.4A1.4 1.4 0 0 0 12.1 13.4L14.2 11.8",
)
# Pie chart: a pie with one slice drawn out (a share of the whole).
CHART_PIE = drawn(
    fill=("M11 5.5A7.5 7.5 0 1 0 18.5 13H11Z", "M13 3.5V11H20.5A7.5 7.5 0 0 0 13 3.5Z"),
)
# Leaf: an upright leaf on its stem, the midrib and two veins (nature, sustainability).
LEAF = drawn(
    fill="M12 3.5C16.5 6.5 18.5 9.5 18.5 12.5A6.5 6.5 0 0 1 5.5 12.5C5.5 9.5 7.5 6.5 12 3.5Z",
    line=("M12 8.5V20.5", "M12 12.5L14.8 10", "M12 15.5L9.2 13"),
)
# Whistle: the referee's whistle: round chamber, mouthpiece and the pea inside.
WHISTLE = drawn(
    fill="M9.5 8.5H19.5A1 1 0 0 1 20.5 9.5V11.5A1 1 0 0 1 19.5 12.5H14.7A5.5 5.5 0 1 1 9.5 8.5Z",
    line="M13 8.5V10.5",
    dot=circ(9.5, 14, 1.2),
)
# Runner: a figure in full stride, leaning into the run (running, athletics).
RUNNER = drawn(
    fill=circ(14.75, 5, 1.75),
    line=(
        poly(8, 10.5, 10.5, 8.5, 14, 8.5, 16.5, 11.5),
        "M14 8.5L11.5 14",
        poly(11.5, 14, 14.5, 16.5, 13.5, 20.5),
        poly(11.5, 14, 9.5, 17.5, 5.5, 17.5),
    ),
)
# Boxing glove: the padded fist, its thumb, and the laced cuff.
BOXING_GLOVE = drawn(
    fill=(
        "M8.5 15V8.5A5 5 0 0 1 13.5 3.5H15A4.5 4.5 0 0 1 19.5 8V12A3 3 0 0 1 16.5 15Z",
        rect(8.5, 16.5, 10, 4, 1.2),
    ),
    line="M8.5 9.5H7.5A3 3 0 0 0 7.5 15.5H8.5",
)
# Dice: one die showing five (chance, games).
DICE = drawn(
    fill=rect(4, 4, 16, 16, 3),
    dot=tuple(circ(x, y, 1.25) for x, y in ((8.5, 8.5), (15.5, 8.5), (12, 12), (8.5, 15.5), (15.5, 15.5))),
)


def _folder(x: float, y: float, w: float, h: float) -> str:
    """A small folder: a tab at the left of its top edge, round corners."""
    return (
        f"M{_number(x)} {_number(y + h - 1)}V{_number(y + 1)}A1 1 0 0 1 {_number(x + 1)} {_number(y)}H{_number(x + 2.6)}L{_number(x + 3.6)} {_number(y + 1)}"
        f"H{_number(x + w - 1)}A1 1 0 0 1 {_number(x + w)} {_number(y + 2)}V{_number(y + h - 1)}A1 1 0 0 1 {_number(x + w - 1)} {_number(y + h)}"
        f"H{_number(x + 1)}A1 1 0 0 1 {_number(x)} {_number(y + h - 1)}Z"
    )


# Folder tree: a root folder and its branch to two folders below (a hierarchy).
FOLDER_TREE = drawn(
    fill=(_folder(3.5, 3.5, 7.5, 5.5), _folder(12.5, 9, 8, 4.5), _folder(12.5, 16, 8, 4.5)),
    line=("M6.5 9V18.25H12.5", "M6.5 11.25H12.5"),
    small=drawn(
        fill=(rect(3.5, 3.5, 7.5, 5, 1.2), rect(13, 9.5, 7.5, 4, 1.2), rect(13, 16.5, 7.5, 4, 1.2)),
        line=("M6.5 8.5V18.5H13", "M6.5 11.5H13"),
    ),
)

# --- batch 4: the meanings the site themes asked for ---------------------------------------
# Ticket: an admission ticket, a notch bitten from each end and a perforated stub.
TICKET_OUTLINE = (
    "M5 5H19A2 2 0 0 1 21 7V10.25A1.75 1.75 0 0 0 21 13.75V17A2 2 0 0 1 19 19H5A2 2 0 0 1 3 17"
    "V13.75A1.75 1.75 0 0 0 3 10.25V7A2 2 0 0 1 5 5Z"
)
TICKET = drawn(
    fill=TICKET_OUTLINE,
    dot=tuple(circ(15, y, 0.9) for y in (8.5, 12, 15.5)),
    small=drawn(fill=TICKET_OUTLINE, line="M15 9V15"),
)
# Vinyl: a record on the circle keyline: its label and spindle, and two grooves catching the light.
VINYL = drawn(
    fill=circ(12, 12, 8.5),
    line=(circ(12, 12, 3.25), arc(12, 12, 6, 200, 250), arc(12, 12, 6, 20, 70)),
    dot=circ(12, 12, 1),
    small=drawn(fill=circ(12, 12, 8.5), line=circ(12, 12, 3.25), dot=circ(12, 12, 1)),
)
# Receipt: a till slip torn off along its teeth, three lines of items.
RECEIPT_SLIP = (
    "M7.5 3.5H16.5A1.5 1.5 0 0 1 18 5V20.5L16.5 19L15 20.5L13.5 19L12 20.5L10.5 19L9 20.5L7.5 19L6 20.5"
    "V5A1.5 1.5 0 0 1 7.5 3.5Z"
)
RECEIPT = drawn(
    fill=RECEIPT_SLIP,
    line=("M9 8H15", "M9 11.5H15", "M9 15H12.5"),
    small=drawn(fill=RECEIPT_SLIP, line=("M9 8.5H15", "M9 12.5H13")),
)
# Pound sign: the sterling sign drawn as two strokes: the hooked stem on its foot, and the bar.
POUND_STEM = "M16.88 6.31A4 4 0 0 0 9.25 8V15.5C9.25 17.7 8.4 19.4 6.5 20.5H17.5"
POUND_BAR = "M6.5 12.5H13.5"
CURRENCY_GBP = drawn(line=(POUND_STEM, POUND_BAR))
# Pencil: a pencil laid on the diagonal, its sharpened point and the band below the rubber.
PENCIL_BODY = "M15.5 4.5A2.83 2.83 0 0 1 19.5 8.5L8.5 19.5L4 20L4.5 15.5Z"
PENCIL = drawn(fill=PENCIL_BODY, line=("M4.5 15.5L8.5 19.5", "M14 6L18 10"))

# --- batch 5: the meanings the academic site theme asked for --------------------------------
# File: the text file's page and folded corner, blank (any file, before its kind).
FILE = drawn(fill=FILE_TEXT.fill, line=FILE_TEXT.line[0])
# Scale: a balance on its stand, a pan hung from each end of the beam (weighing, law, licence).
SCALE_PANS = ("M3.75 14H9.25A2.75 2.75 0 0 1 3.75 14Z", "M14.75 14H20.25A2.75 2.75 0 0 1 14.75 14Z")
SCALE_STAND = ("M12 4V19.5", "M8.5 19.5H15.5")
SCALE_BEAM = "M6.5 6.5H17.5"
SCALE_HANGERS = (poly(3.75, 14, 6.5, 6.5, 9.25, 14), poly(14.75, 14, 17.5, 6.5, 20.25, 14))
# 16 px: the pans filled (solid halves) and hung wider, so each hanger keeps its gap.
SCALE_SMALL_PANS = ("M3 13H8A2.5 3 0 0 1 3 13Z", "M16 13H21A2.5 3 0 0 1 16 13Z")
SCALE_SMALL_HANGERS = (poly(3, 13, 5.5, 6.5, 8, 13), poly(16, 13, 18.5, 6.5, 21, 13))
SCALE = drawn(
    fill=SCALE_PANS,
    line=(*SCALE_STAND, SCALE_BEAM, *SCALE_HANGERS),
    small=drawn(line=(*SCALE_STAND, "M5.5 6.5H18.5", *SCALE_SMALL_HANGERS), dot=SCALE_SMALL_PANS),
)
# Quote: a pair of opening quotation marks, each a round head whose tail sweeps up and over.
# The heads are filled: a ring over a dot of the small-dot radius, so the marks read as
# punctuation, not as the digit six an open loop draws, and carry their neighbours' weight.
QUOTE_X = (6.75, 16.25)
QUOTE_TAILS = tuple(f"M{_number(c - 2)} 16C{_number(c - 2)} 11 {_number(c)} 7.5 {_number(c + 3)} 5.5" for c in QUOTE_X)
QUOTE_COMMAS = tuple(
    f"M{_number(c + 3)} 5.5C{_number(c)} 7.5 {_number(c - 2)} 11 {_number(c - 2)} 16H{_number(c + 2)}L{_number(c + 3)} 5.5Z"
    for c in QUOTE_X
)
QUOTE = drawn(
    line=(*(circ(c, 16, 2) for c in QUOTE_X), *QUOTE_TAILS),
    dot=tuple(circ(c, 16, 1.4) for c in QUOTE_X),
)
# Gauge: the power-mode dial (``core``) lowered 1.5 units, so the dome sits centred in its
# square as a meaning of its own; the OS indicator keeps its place beside its siblings.
GAUGE_DIAL = "M4.5 17A7.8 7.8 0 1 1 19.5 17"
GAUGE_NEEDLE = "M12 16L16.2 11.3"
GAUGE = drawn(line=(GAUGE_DIAL, GAUGE_NEEDLE, circ(12, 16, 1.2)))
