"""Action glyphs: navigation, views, windows, zoom, lists and objects.

Every direction family is drawn once and turned or flipped
(``actions_kit``), so go-up is go-next turned, never redrawn.
"""

from __future__ import annotations

from . import core
from .actions_kit import LENS, WINDOW, arc_arrow, arrow, flip, head, turn
from .base import circ, drawn, poly, rect

# --- go-* -------------------------------------------------------------------
GO_NEXT = drawn(line=arrow(4.5, 12, 19.5, 12))
GO_LAST = drawn(line=(*arrow(4, 12, 15.5, 12), "M19.5 5.5V18.5"))
GO_HOME = drawn(fill="M5.5 19.5V10.5L12 4.5L18.5 10.5V19.5Z", line="M10 19.5V15A2 2 0 0 1 14 15V19.5")
GO_JUMP = drawn(line=arc_arrow((11.5, 17, 6.5), 180, 360))
PAN_END = drawn(line=head(14.5, 12, 0, 4.5))

GO = {
    "go-next": GO_NEXT,
    "go-previous": flip(GO_NEXT),
    "go-up": turn(GO_NEXT, 3),
    "go-down": turn(GO_NEXT, 1),
    "go-last": GO_LAST,
    "go-first": flip(GO_LAST),
    "go-top": turn(GO_LAST, 3),
    "go-bottom": turn(GO_LAST, 1),
    "go-home": GO_HOME,
    "go-jump": GO_JUMP,
    "pan-end": PAN_END,
    "pan-start": flip(PAN_END),
    "pan-up": turn(PAN_END, 3),
    "pan-down": turn(PAN_END, 1),
}

# --- windows and tabs (titlebar glyphs share the 7..17 box of window-close) --
WINDOWS = {
    "window-close": core.SYM["window-close"],
    "window-minimize": drawn(line="M7 16.5H17"),
    "window-maximize": drawn(fill=rect(7, 7, 10, 10, 1.6)),
    "window-restore": drawn(
        fill=rect(6.5, 9.5, 8, 8, 1.4),
        line="M9.5 9.5V8A1.5 1.5 0 0 1 11 6.5H16A1.5 1.5 0 0 1 17.5 8V13A1.5 1.5 0 0 1 16 14.5H14.5",
    ),
    "window-new": drawn(fill=WINDOW, line=("M3.5 8.5H20.5", "M12 11V17M9 14H15")),
    "tab-new": drawn(
        fill="M5.5 19.5V7.5A2 2 0 0 1 7.5 5.5H16.5A2 2 0 0 1 18.5 7.5V19.5",
        line=("M3 19.5H21", "M12 9.5V15.5M9 12.5H15"),
    ),
}

# --- panes: the core Files frame with one solid pane --------------------------
LEFT_PANE = drawn(
    fill=WINDOW,
    line="M9.5 4.5V19.5",
    dot="M6 4.5H9.5V19.5H6A2.5 2.5 0 0 1 3.5 17V7A2.5 2.5 0 0 1 6 4.5Z",
)
TOP_PANE = drawn(
    fill=WINDOW,
    line="M3.5 9.5H20.5",
    dot="M6 4.5H18A2.5 2.5 0 0 1 20.5 7V9.5H3.5V7A2.5 2.5 0 0 1 6 4.5Z",
)
PANES = {
    "view-left-pane": LEFT_PANE,
    "view-right-pane": flip(LEFT_PANE),
    "view-top-pane": TOP_PANE,
    "view-bottom-pane": flip(TOP_PANE, vertical=True),
    "view-dual": drawn(fill=WINDOW, line="M12 4.5V19.5"),
}

# --- view-* -------------------------------------------------------------------
_OUT = (poly(4, 9, 4, 4, 9, 4), poly(15, 4, 20, 4, 20, 9), poly(20, 15, 20, 20, 15, 20), poly(9, 20, 4, 20, 4, 15))
_IN = (poly(4, 9, 9, 9, 9, 4), poly(15, 4, 15, 9, 20, 9), poly(20, 15, 15, 15, 15, 20), poly(9, 20, 9, 15, 4, 15))
EYE = "M3.5 12C5.5 8.2 8.5 6 12 6C15.5 6 18.5 8.2 20.5 12C18.5 15.8 15.5 18 12 18C8.5 18 5.5 15.8 3.5 12Z"
# A strip of pages running past the viewport, with the scroll direction beside it.
CONTINUOUS = drawn(
    fill=rect(4.5, 8, 10, 8, 1.5),
    line=(
        "M4.5 3.5V4.5A1.5 1.5 0 0 0 6 6H13A1.5 1.5 0 0 0 14.5 4.5V3.5",
        "M4.5 20.5V19.5A1.5 1.5 0 0 1 6 18H13A1.5 1.5 0 0 1 14.5 19.5V20.5",
        "M18.5 6V18",
        head(18.5, 5.5, -90, 1.75),
        head(18.5, 18.5, 90, 1.75),
    ),
)
SORT_ASC = drawn(line=(*arrow(6.5, 4.5, 6.5, 19.5), "M11.5 6H14.5", "M11.5 12H17", "M11.5 18H19.5"))
SORT_DESC = drawn(line=(*arrow(6.5, 19.5, 6.5, 4.5), "M11.5 6H19.5", "M11.5 12H17", "M11.5 18H14.5"))

VIEWS = {
    "view-fullscreen": drawn(line=_OUT),
    "view-restore": drawn(line=_IN),
    "view-refresh": drawn(line=arc_arrow((12, 12, 7.5), 60, 330)),
    "view-sort-ascending": SORT_ASC,
    "view-sort-descending": SORT_DESC,
    "view-list": drawn(
        line=("M9.5 6.5H19.5", "M9.5 12H19.5", "M9.5 17.5H19.5"),
        dot=(circ(5.5, 6.5, 1.3), circ(5.5, 12, 1.3), circ(5.5, 17.5, 1.3)),
    ),
    "view-compact": drawn(
        line=("M8 5.5H19.5", "M8 9.75H19.5", "M8 14.25H19.5", "M8 18.5H19.5"),
        dot=(circ(5, 5.5, 1), circ(5, 9.75, 1), circ(5, 14.25, 1), circ(5, 18.5, 1)),
    ),
    "view-grid": drawn(fill=rect(4.5, 4.5, 15, 15, 2.5), line="M9.5 4.5V19.5M14.5 4.5V19.5M4.5 9.5H19.5M4.5 14.5H19.5"),
    "view-app-grid": core.APPS,
    "view-more": drawn(dot=(circ(12, 5.5, 1.4), circ(12, 12, 1.4), circ(12, 18.5, 1.4))),
    "view-more-horizontal": drawn(dot=(circ(5.5, 12, 1.4), circ(12, 12, 1.4), circ(18.5, 12, 1.4))),
    "view-continuous": CONTINUOUS,
    "view-wrapped": drawn(
        line=(
            "M4.5 6.5H19.5",
            "M4.5 12H16.5A2.75 2.75 0 0 1 16.5 17.5H11",
            head(11, 17.5, 180, 2.5),
            "M4.5 17.5H7",
        )
    ),
    "view-pin": drawn(fill="M9.5 4H14.5V9L17.5 13.5H6.5L9.5 9Z", line="M12 13.5V20.5"),
    "view-reveal": drawn(fill=EYE, line=circ(12, 12, 2.5)),
    "view-conceal": drawn(fill=EYE, line=(circ(12, 12, 2.5), "M5 19L19 5")),
}

# --- zoom-*: the core search lens ----------------------------------------------
ZOOM = {
    "zoom-in": drawn(fill=LENS[0], line=(LENS[1], "M10.5 8V13M8 10.5H13")),
    "zoom-out": drawn(fill=LENS[0], line=(LENS[1], "M8 10.5H13")),
    "zoom-original": drawn(fill=LENS[0], line=(LENS[1], rect(8.5, 8.5, 4, 4, 0.8))),
    "zoom-fit-best": drawn(
        fill=circ(11.5, 11.5, 3.5),
        line=(
            "M14.1 14.1L16 16",
            poly(4, 8, 4, 4, 8, 4),
            poly(16, 4, 20, 4, 20, 8),
            poly(20, 16, 20, 20, 16, 20),
            poly(8, 20, 4, 20, 4, 16),
        ),
    ),
}

# --- list-* ---------------------------------------------------------------------
LISTS = {
    "list-add": drawn(line="M12 5V19M5 12H19"),
    "list-remove": drawn(line="M5 12H19"),
    "list-remove-all": drawn(line=("M5 7.5H19", "M5 12H19", "M5 16.5H19")),
    "list-drag-handle": drawn(dot=tuple(circ(x, y, 1.3) for y in (6.5, 12, 17.5) for x in (9, 15))),
}

# --- object-* --------------------------------------------------------------------
FLIP_H = drawn(
    fill=poly(14.5, 6, 20, 18, 14.5, 18, closed=True),
    line="M12 3.5V6M12 10.75V13.25M12 18V20.5",
    dot=poly(9.5, 6, 9.5, 18, 4, 18, closed=True),
)
ROTATE_RIGHT = drawn(fill=rect(4.5, 10.5, 9, 9, 2), line=arc_arrow((9, 15, 9), 270, 355))
OBJECTS = {
    "object-flip-horizontal": FLIP_H,
    "object-flip-vertical": turn(FLIP_H, 1),
    "object-rotate-right": ROTATE_RIGHT,
    "object-rotate-left": flip(ROTATE_RIGHT),
}
