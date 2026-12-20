"""Symbols for apps and websites: the first batch beonux did not draw yet.

Each is one idea on the 24-unit grid (Design Guidelines 0.0.4, Icons,
"Drawing glyphs", p. 35, and "Symbols", p. 37): keylines of a 20 circle,
18 square, 16 x 20 portrait or 20 x 16 landscape, the shield's weight,
at most 12 strokes, round caps and joins, no text, no fills but small dots.
Where beonux already draws a meaning, the catalogue points at that glyph
(``catalog.symbols``); only new drawings are here. The cloud, the card
and the conversation are also the ``saas``, ``payments`` and
``consulting`` theme marks: one drawing each (AGENTS.md rule 7).

Metaphors are beonux's own. Reference icon themes gave names only.
"""

from dataclasses import replace

from .actions_kit import arrow, flip, head
from .base import circ, g, poly, rect

# --- menus and controls --------------------------------------------------------
# Menu: three equal bars, the landscape keyline (view-list has bullets).
OPEN_MENU = g(line=("M4.5 6.5H19.5", "M4.5 12H19.5", "M4.5 17.5H19.5"))

# Checkbox and radio: the selection-mode box (checked) is the one checked
# box; these share its frame and the one dash.
_BOX = rect(4.5, 4.5, 15, 15, 3)
_DASH = "M8.5 12H15.5"
CHECKBOX = g(fill=_BOX)
CHECKBOX_MIXED = g(fill=_BOX, line=_DASH)
_RING = circ(12, 12, 8)
RADIO = g(fill=_RING)
# The chosen dot: a small ring closed by a dot, so it reads solid at 16 px.
RADIO_CHECKED = g(fill=_RING, line=circ(12, 12, 1.9), dot=circ(12, 12, 1.4))
RADIO_MIXED = g(fill=_RING, line=_DASH)

# Completed: a check in a ring (success).
PROCESS_COMPLETED = g(fill=circ(12, 12, 8.5), line=poly(8.2, 12.3, 10.8, 14.8, 15.8, 9.5))

# --- people and places ------------------------------------------------------------
# Heart: two lobes meeting in a point (like, love).
HEART = g(
    fill=(
        "M12 19.8C9 17.9 3.5 14.4 3.5 9.2C3.5 6.6 5.5 4.6 8 4.6C9.7 4.6 11.2 5.6 12 7"
        "C12.8 5.6 14.3 4.6 16 4.6C18.5 4.6 20.5 6.6 20.5 9.2C20.5 14.4 15 17.9 12 19.8Z"
    )
)
# Flag: a pole and a pennant with a notched fly (report, mark).
FLAG = g(fill="M6 4.5H18.5L15.5 8.75L18.5 13H6Z", line="M6 3.5V20.5")
# Language: a globe that speaks, a meridian and the equator in a speech bubble.
LANGUAGE = g(
    fill="M4.64 16.25A8.5 8.5 0 1 1 7.75 19.36L4 20.5Z",
    line=("M12 3.5C8.2 7.5 8.2 16.5 12 20.5C15.8 16.5 15.8 7.5 12 3.5Z", "M3.5 12H20.5"),
)

# --- money and commerce --------------------------------------------------------------
# Cart: a basket on its frame, the handle at the left, two wheels.
CART = g(
    fill="M5.8 7.5H20.5L19 13.5H7Z",
    line=poly(3, 4.5, 5.2, 4.5, 7.6, 16.5, 18.5, 16.5),
    dot=(circ(9, 19.5, 1.4), circ(17, 19.5, 1.4)),
)
# Payment card: a card with its stripe and a line of digits (also the
# ``payments`` theme mark).
PAYMENT_CARD = g(
    fill=rect(3, 5.5, 18, 13, 2.4),
    line=("M3 9.5H21", "M6.5 15H10.5"),
)

# --- data and the web -----------------------------------------------------------------
# Line chart: axes and a polyline that rises and dips (investment adds an arrow).
CHART_LINE = g(
    line=("M4 4.5V20H20", poly(7.5, 15.5, 10.5, 11.5, 13.5, 13.5, 18.5, 7.5)),
    dot=(circ(10.5, 11.5, 1.2), circ(13.5, 13.5, 1.2)),
    small=g(line=("M4 4.5V20H20", poly(7.5, 15.5, 11, 11, 14, 14, 19, 8))),
)
# Cloud: on the landscape keyline (also the ``saas`` theme mark).
CLOUD = g(fill="M7.5 18.5A4.5 4.5 0 0 1 6.6 9.6A6 6 0 0 1 17.6 9.3A4.6 4.6 0 0 1 17 18.5Z")
# Chat: two speech bubbles, a conversation (also the ``consulting`` mark).
CHAT = g(
    fill="M5.5 4H13C14.1 4 15 4.9 15 6V10.5C15 11.6 14.1 12.5 13 12.5H8.5L5.5 15V12.5C4.4 12.5 3.5 11.6 3.5 10.5V6C3.5 4.9 4.4 4 5.5 4Z",
    line="M17.5 9H18.5C19.6 9 20.5 9.9 20.5 11V15.5C20.5 16.6 19.6 17.5 18.5 17.5V20L15.5 17.5H11C9.9 17.5 9 16.6 9 15.5V15",
)

# --- version control: one node and one line weight -------------------------------------
# Branch is the gitg glyph (catalog.symbols); the rest share its nodes.
_R = 2.0
COMMIT = g(fill=circ(12, 12, 3.5), line=("M3.5 12H8.5", "M15.5 12H20.5"))
# Fork: one line that splits in two.
FORK = g(
    fill=(circ(12, 5.5, _R), circ(6.5, 18.5, _R), circ(17.5, 18.5, _R)),
    line=("M12 7.5V9C12 12 6.5 12.5 6.5 16.5", "M12 9C12 12 17.5 12.5 17.5 16.5"),
)
# Merge: two lines that join in one, the fork turned over.
MERGE = flip(FORK, vertical=True)
# Pull request: a branch offered to the main line, an arrow where it would join.
PULL_REQUEST = g(
    fill=(circ(6.5, 5.5, _R), circ(6.5, 18.5, _R), circ(17.5, 5.5, _R)),
    line=("M6.5 7.5V16.5", "M17.5 7.5C17.5 11.5 14.5 13.5 9.5 13.5", head(9.5, 13.5, 180, 2.5)),
)

# --- documents: the page with an opening in its side -----------------------------------
# Export: an arrow leaves the page through its right side.
DOCUMENT_EXPORT = g(
    line=(
        "M15.5 10V7.5L11.5 3.5H6.5A2 2 0 0 0 4.5 5.5V18.5A2 2 0 0 0 6.5 20.5H13.5A2 2 0 0 0 15.5 18.5V16",
        poly(11.5, 3.5, 11.5, 7.5, 15.5, 7.5),
        *arrow(9, 13, 20.5, 13),
    )
)
# Import: an arrow enters the page through its left side.
DOCUMENT_IMPORT = g(
    line=(
        "M8.5 10V5.5A2 2 0 0 1 10.5 3.5H15.5L19.5 7.5V18.5A2 2 0 0 1 17.5 20.5H10.5A2 2 0 0 1 8.5 18.5V16",
        poly(15.5, 3.5, 15.5, 7.5, 19.5, 7.5),
        *arrow(3.5, 13, 15, 13),
    )
)
# Send to: an arrow lifts out of a box and goes on, to another app or device.
SEND_TO = g(
    fill=rect(3.5, 11.5, 9, 9, 2),
    line=("M8 11.5V11A4.5 4.5 0 0 1 12.5 6.5H20", head(20, 6.5, 0)),
)

# --- status ----------------------------------------------------------------------------------
# Keyboard brightness: the keyboard, a key row and the space bar, lit from above.
KEYBOARD_BRIGHTNESS = g(
    fill=rect(3.5, 11, 17, 9, 2.2),
    line=("M9 17H15", "M12 3.5V6M6.2 5.2L7.6 7.2M17.8 5.2L16.4 7.2"),
    dot=tuple(circ(x, 14, 0.8) for x in (7, 10, 14, 17)),
    small=g(fill=rect(3.5, 11, 17, 9, 2.2), line=("M8.5 15.5H15.5", "M12 3.5V6.5M6 5.5L7.5 7.5M18 5.5L16.5 7.5")),
)
# Agent: the Design System's agent Symbol (Symbols sheet, p. 37): a small
# prompt and the dot that says it is waiting. Measured from the sheet.
AGENT = g(line=(poly(5.5, 11, 9, 14.25, 5.5, 17.5), "M11.5 17.5H15.5"), dot=circ(18.5, 9, 0.9))

# --- 16 and 24 px -------------------------------------------------------------------------
PULL_REQUEST = replace(
    PULL_REQUEST,
    small=g(
        fill=PULL_REQUEST.fill, line=("M6.5 7.5V16.5", "M17.5 7.5C17.5 11.5 14.5 13 9.8 13", head(9.5, 13, 180, 3))
    ),
)
