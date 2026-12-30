"""Action glyphs for the niri scrollable-tiling compositor.

niri lays windows out as columns on a horizontal strip and stacks
workspaces vertically. Each action is the thing that moves (drawn solid)
and the one kit arrow showing where it goes; physical directions, so none
of these mirror for right-to-left.
"""

from __future__ import annotations

from .actions_kit import SB, arrow, flip
from .base import drawn, rect

OVERVIEW = drawn(
    fill=(
        rect(3.5, 4.5, 10, 6.5, 1.5),
        rect(15, 4.5, 5.5, 6.5, 1.5),
        rect(3.5, 13, 5.5, 6.5, 1.5),
        rect(10.5, 13, 10, 6.5, 1.5),
    )
)
FLOAT = drawn(
    fill=rect(9.5, 3.5, 11, 9, 2),
    line=(
        "M7.5 8.5H5.5A2 2 0 0 0 3.5 10.5V18.5A2 2 0 0 0 5.5 20.5H14.5A2 2 0 0 0 16.5 18.5V14.5",
        "M10 14.5V20.5",
    ),
)
_COLUMN = (rect(3.5, 3.5, 9, 17, 2), "M3.5 12H12.5")
CONSUME = drawn(fill=_COLUMN[0], line=(_COLUMN[1], *arrow(20.5, 16, 15.5, 16, SB)))
EXPEL = drawn(fill=_COLUMN[0], line=(_COLUMN[1], *arrow(15, 16, 20.5, 16, SB)))
COLUMN_RIGHT = drawn(line=arrow(12.5, 12, 20.5, 12), dot=rect(3.5, 4.5, 6, 15, 1.5))
WORKSPACE_DOWN = drawn(line=arrow(12, 12, 12, 20.5), dot=rect(4.5, 3.5, 15, 6, 1.5))

NIRI = {
    "niri-overview": OVERVIEW,
    "window-float": FLOAT,
    "window-consume": CONSUME,
    "window-expel": EXPEL,
    "column-move-right": COLUMN_RIGHT,
    "column-move-left": flip(COLUMN_RIGHT),
    "workspace-down": WORKSPACE_DOWN,
    "workspace-up": flip(WORKSPACE_DOWN, vertical=True),
}
