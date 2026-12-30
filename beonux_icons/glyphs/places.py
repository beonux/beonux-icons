"""Place glyphs: embossed on the folder (library scale, full 24 grid).

The folder renderer shrinks these to the emboss footprint, so they are
drawn as ordinary full-size glyphs. Strokes stay few and bold.
"""

from .base import arc, circ, drawn, poly, rect

VIDEOS = drawn(
    fill=rect(3.5, 5.5, 17, 13, 2.5),
    line=poly(10.2, 9, 15, 12, 10.2, 15, closed=True),
)
# Desktop: the screen at rest on its stand.
DESKTOP = drawn(
    fill=rect(3, 4.5, 18, 12, 2.2),
    line="M8.5 20H15.5M12 16.5V20",
)
# Templates: a sheet waiting inside four crop marks.
TEMPLATES = drawn(
    line=(
        "M3.5 8V3.5H8M16 3.5H20.5V8M20.5 16V20.5H16M8 20.5H3.5V16",
        rect(8, 7.5, 8, 9, 1.2),
    ),
)
# Public share: two people side by side.
PUBLICSHARE = drawn(
    line=(
        circ(8.5, 8.5, 2.8),
        circ(16, 9.5, 2.3),
        "M3.5 19.5C3.5 15.8 5.6 14 8.5 14S13.5 15.8 13.5 19.5",
        "M15 14.7C18.3 14.3 20.5 16 20.5 19.5",
    ),
)
RECENT = drawn(
    fill=circ(12, 12, 8.5),
    line=poly(12, 7, 12, 12, 15.5, 14),
)
# Remote: a cloud, the far place a folder can live.
REMOTE = drawn(
    fill="M7.5 18.5H17A4 4 0 0 0 17.6 10.5A5.6 5.6 0 0 0 6.9 9.7A4.4 4.4 0 0 0 7.5 18.5Z",
)
SAVED_SEARCH = drawn(
    fill=circ(10.5, 10.5, 6),
    line=("M14.8 14.8L19.5 19.5", arc(10.5, 10.5, 3.3, 200, 270)),
)
# Drop target: an arrow sinking into the opened folder.
DRAG_ACCEPT = drawn(line=("M12 4V15", poly(7.5, 10.5, 12, 15, 16.5, 10.5)))

# Trash: a bin with ribs; full adds crumpled sheets rising above the rim.
_BIN = "M6 8.5L7 18.5C7.1 19.6 8 20.5 9.1 20.5H14.9C16 20.5 16.9 19.6 17 18.5L18 8.5Z"
TRASH = drawn(
    fill=_BIN,
    line=("M4.5 6H19.5", "M10 6V4H14V6", "M10.2 11.5V17.5M13.8 11.5V17.5"),
)
TRASH_FULL = drawn(
    fill=(_BIN, poly(8.2, 8.5, 8.8, 3.5, 13.2, 4.1, 12.8, 8.5, closed=True), circ(15.7, 6.4, 2.1)),
    line=("M4.5 8.5H19.5", "M10.2 11.5V17.5M13.8 11.5V17.5"),
)
BOOKMARKS = drawn(fill="M7.5 3.5H16.5C17.1 3.5 17.5 3.9 17.5 4.5V20.5L12 16.5L6.5 20.5V4.5C6.5 3.9 6.9 3.5 7.5 3.5Z")
# Server: two racked units, each with a drive slot and an LED.
SERVER = drawn(
    fill=(rect(4, 4, 16, 7, 1.8), rect(4, 13, 16, 7, 1.8)),
    line="M7.5 7.5H11.5M7.5 16.5H11.5",
    dot=(circ(16.5, 7.5, 0.9), circ(16.5, 16.5, 0.9)),
)

# Projects: a milestone flag planted on the way to a goal.
PROJECTS = drawn(fill="M6.5 4H18.5L16 8.25L18.5 12.5H6.5Z", line="M6.5 4V20.5")
# Git repository: a history that branches and joins.
GIT = drawn(
    fill=(circ(7.5, 5.5, 2.2), circ(7.5, 18.5, 2.2), circ(16.5, 8.5, 2.2)),
    line=("M7.5 7.7V16.3", "M16.5 10.7C16.5 14.5 7.5 12.5 7.5 16.3"),
)
# Screenshots: the viewfinder corners around a shutter.
SCREENSHOTS = drawn(
    fill=circ(12, 12, 3.5),
    line=(
        "M4 9V6C4 4.9 4.9 4 6 4H9",
        "M15 4H18C19.1 4 20 4.9 20 6V9",
        "M20 15V18C20 19.1 19.1 20 18 20H15",
        "M9 20H6C4.9 20 4 19.1 4 18V15",
    ),
)
