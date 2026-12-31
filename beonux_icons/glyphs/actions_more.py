"""Action glyphs: sharing, tagging, transfer, capture and object tools.

Built from the shared kit (``actions_kit``): the one page, the one window
frame and the one arrow head, so these read as the same hand as the rest.
"""

from __future__ import annotations

from .actions_kit import PAGE_CUT, SB, WINDOW, arrow, badge_up, flip, head
from .base import circ, drawn, poly, rect

# --- share, tag, filter ----------------------------------------------------------
SHARE = drawn(
    fill=(circ(6.5, 12, 2.5), circ(17.5, 6, 2.5), circ(17.5, 18, 2.5)),
    line=("M8.7 10.8L15.3 7.2", "M8.7 13.2L15.3 16.8"),
)
TAG = drawn(
    fill=(
        "M3.5 11.2V5.5A2 2 0 0 1 5.5 3.5H11.2A2 2 0 0 1 12.6 4.1L19.9 11.4A2 2 0 0 1 19.9 14.2"
        "L14.2 19.9A2 2 0 0 1 11.4 19.9L4.1 12.6A2 2 0 0 1 3.5 11.2Z"
    ),
    line=circ(8.5, 8.5, 1.5),
)
FILTER = drawn(fill="M4.5 4.5H19.5A0.8 0.8 0 0 1 20.1 5.8L14 12.5V18L10 20V12.5L3.9 5.8A0.8 0.8 0 0 1 4.5 4.5Z")

# --- panes and windows (the core Files frame) ----------------------------------------
SIDEBAR_HIDE = drawn(fill=WINDOW, line=("M9.5 4.5V19.5", head(13.5, 12, 180, SB)))
PIP = drawn(fill=WINDOW, dot=rect(11.5, 11.5, 6.5, 5.5, 1.2))
PIP_OUT = drawn(fill=WINDOW, line=(rect(11.5, 11.5, 6.5, 5.5, 1.2), *arrow(10, 10, 6.5, 7.5, SB)))
EXTERNAL = drawn(
    line=(
        "M10.5 5.5H6.5A2 2 0 0 0 4.5 7.5V17.5A2 2 0 0 0 6.5 19.5H16.5A2 2 0 0 0 18.5 17.5V13.5",
        "M11.5 12.5L19.5 4.5",
        poly(14.5, 4.5, 19.5, 4.5, 19.5, 9.5),
    )
)

# --- transfer: the save tray, arrow leaving ---------------------------------------------
TRAY = "M4.5 13.5V18.5A2 2 0 0 0 6.5 20.5H17.5A2 2 0 0 0 19.5 18.5V13.5"
UPLOAD = drawn(line=(*arrow(12, 15, 12, 3.5), TRAY))
DOCUMENT_UPLOAD = drawn(line=(*PAGE_CUT, *badge_up()))

# --- archive: a lidded box -----------------------------------------------------------------
_LID = rect(3.5, 4.5, 17, 4.5, 1.2)
_BOX = "M5 9V17.5A2 2 0 0 0 7 19.5H17A2 2 0 0 0 19 17.5V9"
ARCHIVE_INSERT = drawn(fill=_LID, line=(_BOX, *arrow(12, 11, 12, 17, 2)))
ARCHIVE_EXTRACT = drawn(fill=_LID, line=(_BOX, *arrow(12, 17.5, 12, 11.5, 2)))

# --- object tools -------------------------------------------------------------------------------
EYEDROPPER = drawn(
    fill=poly(12.5, 9.5, 14.5, 11.5, 7, 19, 5, 19, 5, 17, closed=True),
    line=("M11 7L17 13", "M12.6 8.6L16.1 5.1A2 2 0 0 1 18.9 7.9L15.4 11.4"),
)
CROP = drawn(line=("M7 3.5V17H20.5", "M3.5 7H17V20.5"))
RENAME = drawn(
    line=(
        "M12.5 8H5.5A2 2 0 0 0 3.5 10V14A2 2 0 0 0 5.5 16H12.5",
        "M15.5 8H18.5A2 2 0 0 1 20.5 10V14A2 2 0 0 1 18.5 16H15.5",
        "M14 5V19",
        "M12 5H16M12 19H16",
        "M6.5 12H10",
    )
)
DUPLICATE = drawn(
    fill=rect(8.5, 8.5, 12, 12, 2),
    line=(
        "M15.5 8.5V5.5A2 2 0 0 0 13.5 3.5H5.5A2 2 0 0 0 3.5 5.5V13.5A2 2 0 0 0 5.5 15.5H8.5",
        "M14.5 11.5V17.5M11.5 14.5H17.5",
    ),
)
SELECTION = drawn(fill=rect(4.5, 4.5, 15, 15, 3), line=poly(8.5, 12, 11, 14.5, 15.5, 9.5))

# --- screenshots: the viewfinder corners around what is captured ------------------------------
_FINDER = (
    poly(3.5, 7.5, 3.5, 3.5, 7.5, 3.5),
    poly(16.5, 3.5, 20.5, 3.5, 20.5, 7.5),
    poly(20.5, 16.5, 20.5, 20.5, 16.5, 20.5),
    poly(7.5, 20.5, 3.5, 20.5, 3.5, 16.5),
)
SCREENSHOT_SCREEN = drawn(fill=circ(12, 12, 3.5), line=_FINDER)
SCREENSHOT_WINDOW = drawn(fill=rect(7.5, 8, 9, 8, 1.5), line=(*_FINDER, "M7.5 10.5H16.5"))
SCREENSHOT_REGION = drawn(
    line=(
        poly(3.5, 7, 3.5, 3.5, 7, 3.5),
        poly(11, 3.5, 14.5, 3.5, 14.5, 7),
        poly(7, 14.5, 3.5, 14.5, 3.5, 11),
        "M17.5 14.5V20.5M14.5 17.5H20.5",
    )
)

MORE = {
    "share": SHARE,
    "tag": TAG,
    "view-filter": FILTER,
    "sidebar-hide": SIDEBAR_HIDE,
    "sidebar-hide-right": flip(SIDEBAR_HIDE),
    "view-pip": PIP,
    "pip-out": PIP_OUT,
    "external-link": EXTERNAL,
    "upload": UPLOAD,
    "document-upload": DOCUMENT_UPLOAD,
    "archive-insert": ARCHIVE_INSERT,
    "archive-extract": ARCHIVE_EXTRACT,
    "color-select": EYEDROPPER,
    "image-crop": CROP,
    "document-rename": RENAME,
    "edit-duplicate": DUPLICATE,
    "selection-mode": SELECTION,
    "object-select": drawn(line=poly(5.5, 12.5, 10, 17, 18.5, 7.5)),
    "checkbox-checked": drawn(fill=rect(4.5, 4.5, 15, 15, 3.5), line=poly(8.5, 12.2, 11, 14.7, 15.5, 9.6)),
    "screenshot-screen": SCREENSHOT_SCREEN,
    "screenshot-window": SCREENSHOT_WINDOW,
    "screenshot-region": SCREENSHOT_REGION,
}
