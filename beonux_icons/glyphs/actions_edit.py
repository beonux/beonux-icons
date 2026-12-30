"""Action glyphs: editing, documents, formatting, insertion and help.

Documents all use the one page (``actions_kit.PAGE``); a document action is
the page opened at its lower-right corner with the action mark in the gap.
"""

from __future__ import annotations

from .actions_kit import (
    FOLDER_CUT,
    PAGE,
    PAGE_CUT,
    SB,
    arrow,
    badge_clock,
    badge_down,
    badge_lens,
    badge_out,
    badge_pencil,
    badge_plus,
    badge_right,
    badge_undo,
    badge_x,
    flip,
    head,
    shift,
    spin,
)
from .base import circ, drawn, poly, rect

# --- edit-* ---------------------------------------------------------------------
_CORNERS = (
    poly(4, 7.5, 4, 4, 7.5, 4),
    poly(16.5, 4, 20, 4, 20, 7.5),
    poly(20, 16.5, 20, 20, 16.5, 20),
    poly(7.5, 20, 4, 20, 4, 16.5),
)
UNDO = drawn(line=("M5.5 9.5H14.5A5 5 0 0 1 14.5 19.5H9.5", head(5.5, 9.5, 180)))
CLEAR = drawn(
    fill="M9 5.5H18.5A2 2 0 0 1 20.5 7.5V16.5A2 2 0 0 1 18.5 18.5H9L3.5 12Z",
    line="M11.5 9.5L16.5 14.5M16.5 9.5L11.5 14.5",
)
_LINES = ("M4 5.5H20", "M4 10H20", "M4 14.5H10.5")
_SWAP = (*arrow(13, 15, 20.5, 15, 2), *arrow(20.5, 19, 13, 19, 2))

EDIT = {
    "edit-copy": drawn(
        fill=rect(8.5, 8.5, 11, 12, 2),
        line="M15.5 8.5V5.5A2 2 0 0 0 13.5 3.5H6.5A2 2 0 0 0 4.5 5.5V13.5A2 2 0 0 0 6.5 15.5H8.5",
    ),
    "edit-cut": drawn(
        fill=(circ(7.5, 17.5, 2.5), circ(16.5, 17.5, 2.5)),
        line=("M8.9 15.4L16.5 3.5", "M15.1 15.4L7.5 3.5"),
    ),
    "edit-paste": drawn(
        fill=rect(8.5, 3.5, 7, 3.5, 1.2),
        line=(
            "M8.5 5H7.5A2 2 0 0 0 5.5 7V18.5A2 2 0 0 0 7.5 20.5H16.5A2 2 0 0 0 18.5 18.5V7A2 2 0 0 0 16.5 5H15.5",
            "M9 11.5H15",
            "M9 15H13",
        ),
    ),
    "edit-delete": drawn(
        fill="M6.5 6.5L7.4 18.6A2 2 0 0 0 9.4 20.5H14.6A2 2 0 0 0 16.6 18.6L17.5 6.5Z",
        line=(
            "M4.5 6.5H19.5",
            "M9.5 6.5V5A1.5 1.5 0 0 1 11 3.5H13A1.5 1.5 0 0 1 14.5 5V6.5",
            "M10.5 10V17M13.5 10V17",
        ),
    ),
    "edit-clear": CLEAR,
    "edit-clear-all": drawn(line=(*_LINES, *badge_x())),
    "edit-find-replace": drawn(fill=circ(9, 9, 5), line=("M12.6 12.6L13.5 13.5", *_SWAP)),
    "edit-select-all": drawn(fill=rect(8.5, 8.5, 7, 7, 1.2), line=_CORNERS),
    "edit-undo": UNDO,
    "edit-redo": flip(UNDO),
}

# --- document-* -------------------------------------------------------------------
_PRINTER_BODY = "M7.5 16.5H6A2 2 0 0 1 4 14.5V10.5A2 2 0 0 1 6 8.5H18A2 2 0 0 1 20 10.5V14.5A2 2 0 0 1 18 16.5H16.5"


def _page(*badge: str, dots: tuple[str, ...] = ()):
    """The opened page with a badge in its corner."""
    return drawn(line=(*PAGE_CUT, *badge), dot=dots)


DOCUMENT = {
    "document-new": _page(*badge_plus()),
    "document-open": drawn(
        fill="M3.5 18.5L6.3 11.6A1.6 1.6 0 0 1 7.8 10.5H19.4A1.1 1.1 0 0 1 20.4 12L17.9 18.3A2 2 0 0 1 16 19.5H4.5A1 1 0 0 1 3.5 18.5Z",
        line="M3.5 18.5V6.5A2 2 0 0 1 5.5 4.5H9L11 6.5H16.5A2 2 0 0 1 18.5 8.5V10.5",
    ),
    "document-open-recent": _page(*badge_clock()),
    "document-page-setup": drawn(fill=PAGE[0], line=(PAGE[1], *arrow(12, 14, 15.5, 14, 2), *arrow(12, 14, 8.5, 14, 2))),
    "document-print": drawn(
        fill=(rect(7.5, 13.5, 9, 7, 1),),
        line=("M7.5 8.5V5.5A1 1 0 0 1 8.5 4.5H15.5A1 1 0 0 1 16.5 5.5V8.5", _PRINTER_BODY),
        dot=circ(16.75, 11.25, 0.9),
    ),
    "document-print-preview": _page(*badge_lens()),
    "document-properties": drawn(
        fill=PAGE[0],
        line=(
            PAGE[1],
            "M8.5 12.5H11.25M13.75 12.5H15.5",
            "M8.5 16.5H9.25M11.75 16.5H15.5",
            circ(12.5, 12.5, 1.25),
            circ(10.5, 16.5, 1.25),
        ),
    ),
    "document-revert": _page(*badge_undo()),
    "document-save": drawn(
        line=(*arrow(12, 3.5, 12, 14.5), "M4.5 13.5V18.5A2 2 0 0 0 6.5 20.5H17.5A2 2 0 0 0 19.5 18.5V13.5"),
    ),
    "document-save-as": _page(*badge_down()),
    "document-send": _page(*badge_right()),
    "document-export": _page(*badge_out()),
    "document-edit": _page(*badge_pencil()),
    "document-close": _page(*badge_x()),
    "folder-new": drawn(line=(*FOLDER_CUT, *badge_plus())),
}

# --- format-* ----------------------------------------------------------------------
_ROWS = (5.5, 10, 14.5, 19)


def _justify(spans: tuple[tuple[float, float], ...]):
    return drawn(line=tuple(f"M{a} {y}H{b}" for (a, b), y in zip(spans, _ROWS, strict=True)))


INDENT_MORE = drawn(
    line=("M4.5 5.5H19.5", "M11.5 10H19.5", "M11.5 14.5H19.5", "M4.5 19H19.5", head(8, 12.25, 0, SB)),
)
INDENT_LESS = drawn(
    line=("M4.5 5.5H19.5", "M11.5 10H19.5", "M11.5 14.5H19.5", "M4.5 19H19.5", head(5, 12.25, 180, SB)),
)
# Letterforms (the one place text is drawn): cap height 5.5..18.5, one stroke weight.
BOLD = drawn(line="M8 12H13.5A3.25 3.25 0 0 1 13.5 18.5H8V5.5H12.75A3.25 3.25 0 0 1 12.75 12")
ITALIC = drawn(line=("M10.5 5.5H17", "M7 18.5H13.5", "M13.75 5.5L10.25 18.5"))
UNDERLINE = drawn(line=("M7.5 4V12A4.5 4.5 0 0 0 16.5 12V4", "M5.5 20H18.5"))
STRIKE = drawn(
    line=(
        "M16.25 7.75C15.7 6.3 14.2 5.5 12 5.5C9.5 5.5 7.75 6.75 7.75 8.9C7.75 10.3 8.6 11.1 10 11.5",
        "M14.6 12.9C15.8 13.5 16.4 14.3 16.4 15.4C16.4 17.4 14.6 18.5 12 18.5C9.6 18.5 7.9 17.6 7.5 16",
        "M4.5 12.2H19.5",
    )
)
DIRECTION_LTR = drawn(line=("M4.5 5.5H19.5", "M4.5 10H14", *arrow(4.5, 16.5, 19.5, 16.5)))

FORMAT = {
    "format-justify-left": _justify(((4.5, 19.5), (4.5, 14.5), (4.5, 19.5), (4.5, 12))),
    "format-justify-center": _justify(((4.5, 19.5), (7.5, 16.5), (4.5, 19.5), (8.5, 15.5))),
    "format-justify-right": _justify(((4.5, 19.5), (9.5, 19.5), (4.5, 19.5), (12, 19.5))),
    "format-justify-fill": _justify(((4.5, 19.5), (4.5, 19.5), (4.5, 19.5), (4.5, 19.5))),
    "format-indent-more": INDENT_MORE,
    "format-indent-less": INDENT_LESS,
    "format-text-direction-ltr": DIRECTION_LTR,
    "format-text-direction-rtl": flip(DIRECTION_LTR),
    "format-text-bold": BOLD,
    "format-text-italic": ITALIC,
    "format-text-underline": UNDERLINE,
    "format-text-strikethrough": STRIKE,
}

# --- insert-* (the object, opened for the + badge) ----------------------------------
_LINK = drawn(
    line=(
        "M11 9.5H6A2.5 2.5 0 0 0 6 14.5H11",
        "M13 9.5H18A2.5 2.5 0 0 1 18 14.5H13",
        "M9 12H15",
    )
)
_LINK_SET = shift(spin(_LINK, -45), -2.5, -2.5)

INSERT = {
    "insert-image": drawn(
        line=(
            "M11 19.5H5.5A2 2 0 0 1 3.5 17.5V6.5A2 2 0 0 1 5.5 4.5H18.5A2 2 0 0 1 20.5 6.5V11",
            poly(3.5, 16, 8, 11.5, 11.5, 15),
            circ(14.5, 9, 1.5),
            *badge_plus(),
        )
    ),
    "insert-link": drawn(line=(*_LINK_SET.line, *badge_plus())),
    "insert-object": drawn(
        line=(
            poly(9.5, 3.5, 15, 6.5, 15, 12.5, 9.5, 15.5, 4, 12.5, 4, 6.5, closed=True),
            poly(4, 6.5, 9.5, 9.5, 15, 6.5),
            "M9.5 9.5V15.5",
            *badge_plus(),
        )
    ),
    "insert-text": drawn(line=(*_LINES, *badge_plus())),
}

# --- tools and help ----------------------------------------------------------------
TOOLS = {
    "tools-check-spelling": drawn(fill=rect(3.5, 4.5, 13, 7, 2.5), line=poly(9.5, 16, 12.5, 19, 19.5, 12)),
}

HELP = {
    "help-info": drawn(fill=circ(12, 12, 8), line="M12 11V16.5", dot=circ(12, 8, 1)),
    "help-contents": drawn(
        fill="M12 6.5C10.5 5 8 4.5 4 4.5V17.5C8 17.5 10.5 18 12 19.5C13.5 18 16 17.5 20 17.5V4.5C16 4.5 13.5 5 12 6.5Z",
        line="M12 6.5V19.5",
    ),
    "help-faq": drawn(
        fill="M6 4.5H18A2.5 2.5 0 0 1 20.5 7V14A2.5 2.5 0 0 1 18 16.5H11.5L7.5 20V16.5H6A2.5 2.5 0 0 1 3.5 14V7A2.5 2.5 0 0 1 6 4.5Z",
        line="M10 8.8A2 2 0 1 1 12.9 10.6C12.4 10.9 12 11.3 12 11.9V12.2",
        dot=circ(12, 14.2, 0.85),
    ),
}
