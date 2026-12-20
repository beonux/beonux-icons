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
from .base import _n, circ, g, poly, rect

# --- signals -------------------------------------------------------------------
# Activity: a pulse trace that ends in the live point (the reading now).
ACTIVITY = g(
    line=poly(3.5, 12, 6.5, 12, 8.5, 7.5, 12, 17.5, 14.5, 9.5, 16, 12, 17, 12),
    dot=circ(19.5, 12, 1.4),
)
# Audio lines: five bars of an uneven waveform, the loudest in the middle.
AUDIO_LINES = g(line=("M4 10.5V13.5", "M8 7V17", "M12 4V20", "M16 8V16", "M20 10V14"))
# Transfer: two opposed arrows, one going and one coming back.
ARROW_LEFT_RIGHT = g(
    line=("M4.5 8H19.5", head(19.5, 8, 0, 3), "M19.5 16H4.5", head(4.5, 16, 180, 3)),
)

# --- money and places ------------------------------------------------------------
# Banknote: a note on the landscape keyline, its round medallion and two dots.
BANKNOTE = g(
    fill=rect(3, 6, 18, 12, 2),
    line=circ(12, 12, 2.75),
    dot=(circ(6.75, 12, 1), circ(17.25, 12, 1)),
)
# Store: a shop front: a scalloped awning over an open front and its door.
_SCALLOP = 17 / 6
STORE = g(
    fill=(
        f"M3.5 9L5 4.5H19L20.5 9A{_n(_SCALLOP)} {_n(_SCALLOP)} 0 0 1 14.83 9"
        f"A{_n(_SCALLOP)} {_n(_SCALLOP)} 0 0 1 9.17 9A{_n(_SCALLOP)} {_n(_SCALLOP)} 0 0 1 3.5 9Z",
    ),
    line=("M5 12V20.5H19V12", "M10 20.5V16.5A2 2 0 0 1 14 16.5V20.5"),
)
# Building: an office tower with its annex on a ground line, windows as dots.
BUILDING = g(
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
FILES = g(
    fill="M10 7H15L19 11V18.5A2 2 0 0 1 17 20.5H10A2 2 0 0 1 8 18.5V9A2 2 0 0 1 10 7Z",
    line=("M5 16.5V5.5A2 2 0 0 1 7 3.5H13", poly(15, 7, 15, 11, 19, 11)),
)
# List checks: two ticked rows and one still open, each with its line.
LIST_CHECKS = g(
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
SEARCH_CHECK = g(fill=LENS[0], line=(LENS[1], poly(8.2, 10.6, 9.9, 12.3, 12.9, 9.1)))

# --- devices -------------------------------------------------------------------------
# Monitor and phone: one layout on two screens (responsive).
MONITOR_SMARTPHONE = g(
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
LIGHTBULB = g(
    fill="M9.2 16C9.2 13.6 6 12.3 6 9A6 6 0 0 1 18 9C18 12.3 14.8 13.6 14.8 16Z",
    line=("M9.5 18.5H14.5", "M10.5 20.5H13.5", "M9.3 8.2A3 3 0 0 1 11.6 6"),
)
# Feather: a quill's vane on its shaft, one barb parted (light, writing).
FEATHER = g(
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
        return f"{_n(cx + px * across + ux * along)} {_n(cy + py * across + uy * along)}"

    t = math.sqrt(big**2 - half**2)
    s = math.sqrt(big**2 - slot**2)
    r = _n(big)
    return (
        f"M{at(half, t)}L{at(half, reach)}A{_n(half)} {_n(half)} 0 0 1 {at(-half, reach)}"
        f"L{at(-half, t)}A{r} {r} 0 0 1 {at(-slot, -s)}L{at(-slot, -depth)}"
        f"L{at(slot, -depth)}L{at(slot, -s)}A{r} {r} 0 0 1 {at(half, t)}Z"
    )


# Wrench: a spanner, its jaw open at the top right (configure, repair).
WRENCH = g(fill=wrench())

# --- feedback ------------------------------------------------------------------------------
# Thumbs up: a hand raising its thumb above a cuff (approve, helpful).
THUMBS_UP = g(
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
HELMET = g(
    fill="M3.5 14C3.5 9 8 5.5 13.5 5.5C18 5.5 20.5 8.5 20.5 12C20.5 14 19.5 15.5 17.5 15.5H5A1.5 1.5 0 0 1 3.5 14Z",
    line=("M8 9.5L9.5 12.5", "M12.5 8.5L13.5 11.5", "M16.8 9.2L17.3 12.3", "M7 15.5L9 19.5H12"),
)

# --- batch 2: P0 meanings with no drawing yet --------------------------------------------
# File text: a page with its folded corner and three lines of text.
FILE_TEXT = g(
    fill="M7 3.5H13.5L18.5 8.5V18.5A2 2 0 0 1 16.5 20.5H7.5A2 2 0 0 1 5.5 18.5V5A1.5 1.5 0 0 1 7 3.5Z",
    line=(poly(13.5, 3.5, 13.5, 8.5, 18.5, 8.5), "M8.5 12H15.5", "M8.5 15H15.5", "M8.5 18H12.5"),
)
# Bank: a pediment over three columns on one step (an institution).
BANK = g(
    fill=poly(12, 3.5, 20, 7.5, 4, 7.5, closed=True),
    line=("M7 10.5V16.5M12 10.5V16.5M17 10.5V16.5", "M4 19.5H20"),
)
# Shield: the core shield on its own (protection, before any verdict).
SHIELD = g(fill="M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z")
