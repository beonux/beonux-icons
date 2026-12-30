"""Mimetype glyphs, part three: media, archives, trust, system files."""

from .base import arc, circ, drawn, poly, rect

# --- Images and media -----------------------------------------------------
IMAGE = drawn(
    fill=rect(3.5, 5, 17, 14, 2.2),
    line=poly(3.8, 16.5, 9, 11.3, 13, 15.3, 15.5, 12.8, 20.2, 17.5),
    dot=circ(15.5, 9, 1.4),
)
# Layered image: a stack of canvases, front one carrying the picture.
LAYERS = drawn(
    fill=rect(3.5, 9.5, 11.5, 10, 1.8),
    line=(
        "M7 9.5V8C7 7.2 7.7 6.5 8.5 6.5H16.5C17.3 6.5 18 7.2 18 8V15C18 15.8 17.3 16.5 16.5 16.5H15",
        "M10.5 6.5V5C10.5 4.2 11.2 3.5 12 3.5H19.5C20.3 3.5 21 4.2 21 5V12C21 12.8 20.3 13.5 19.5 13.5H18",
        poly(3.8, 17.5, 7.3, 14, 10, 16.5, 11.5, 15, 14.8, 18.3),
    ),
    small=drawn(
        fill=rect(3.5, 8.5, 12, 11, 2),
        line="M8 8.5V6.5C8 5.7 8.7 5 9.5 5H19C19.8 5 20.5 5.7 20.5 6.5V14C20.5 14.8 19.8 15.5 19 15.5H15.5",
    ),
)
MODEL = drawn(
    fill="M12 3.5L19.5 7.8V16.2L12 20.5L4.5 16.2V7.8Z",
    line=(poly(4.5, 7.8, 12, 12, 19.5, 7.8), "M12 12V20.5"),
)
AUDIO = drawn(
    line=(
        "M4.5 10.5V13.5",
        "M7.5 7.5V16.5",
        "M10.5 4.5V19.5",
        "M13.5 8V16",
        "M16.5 6V18",
        "M19.5 10V14",
    ),
    small=drawn(line=("M5.5 9.5V14.5", "M9.8 5V19", "M14.2 7.5V16.5", "M18.5 10V14")),
)
PLAYLIST = drawn(
    line=("M4.5 6.5H16.5", "M4.5 10.5H16.5", "M4.5 14.5H11", "M18.5 17.5V9.5L20.5 10.3"),
    fill=circ(16.6, 17.5, 1.9),
)
VIDEO = drawn(
    fill=(rect(3.5, 5, 17, 14, 2.2), poly(10.2, 9, 15, 12, 10.2, 15, closed=True)),
    dot=(
        circ(6.2, 8.2, 0.8),
        circ(6.2, 12, 0.8),
        circ(6.2, 15.8, 0.8),
        circ(17.8, 8.2, 0.8),
        circ(17.8, 12, 0.8),
        circ(17.8, 15.8, 0.8),
    ),
)
# Font: the broad nib of the letterer, never a letter.
FONT = drawn(
    fill="M12 3.5L17 9.5L14.2 17.5H9.8L7 9.5Z",
    line=("M12 3.5V11.5", circ(12, 13, 1.5), "M9.5 20.5H14.5"),
    small=drawn(fill="M12 3.5L17.5 10L14.5 19H9.5L6.5 10Z", line="M12 3.5V13"),
)
THEME = drawn(
    fill="M12 4C7.3 4 4 7.4 4 11.8C4 16.3 7.6 20 12 20C13.3 20 13.7 19.1 13.2 18.2C12.5 16.9 13.4 15.5 14.9 15.5"
    "H17C18.9 15.5 20 14.2 20 12.2C20 7.6 16.5 4 12 4Z",
    dot=(circ(8, 12, 1.3), circ(9.5, 8, 1.3), circ(14, 7.8, 1.3)),
)

# --- Archives and packages ------------------------------------------------
# Package: a shipping carton sealed with its tape.
PACKAGE = drawn(
    fill=rect(4, 6.5, 16, 13.5, 2),
    line=(poly(10, 6.5, 10, 11.5, 12, 10.5, 14, 11.5, 14, 6.5), "M7 16.5H10.5"),
)
# Archive: the lidded storage box.
ARCHIVE = drawn(
    fill=(rect(3.5, 4.5, 17, 4.5, 1.2), rect(5, 9, 14, 10.5, 1.6)),
    line="M10 12.5H14",
)
JAR = drawn(
    fill=(rect(7, 3.5, 10, 3.5, 1), rect(5.5, 8.5, 13, 12, 2.5)),
    line=("M8.5 7V8.5M15.5 7V8.5", "M9 13H15", "M9 16H13"),
)
DISK_IMAGE = drawn(
    fill=circ(12, 12, 8),
    line=(circ(12, 12, 2.2), arc(12, 12, 5.1, 200, 250)),
    small=drawn(fill=circ(12, 12, 8.5), line=circ(12, 12, 2.5)),
)

# --- Transfer -------------------------------------------------------------
PARTIAL = drawn(
    line=(arc(12, 12, 8, -90, 165), "M12 8V15.5", poly(9, 12.8, 12, 15.8, 15, 12.8)),
    dot=(circ(4.1, 10.6, 0.9), circ(6.3, 6.3, 0.9), circ(9.9, 4.3, 0.9)),
)
SWARM = drawn(
    fill=(circ(12, 6, 2.5), circ(5.8, 17, 2.5), circ(18.2, 17, 2.5)),
    line=("M10.8 8.2L7 14.8", "M13.2 8.2L17 14.8", "M8.3 17H15.7"),
)
NEWS = drawn(
    fill="M4.5 4.5H15.5V18C15.5 18.8 16.2 19.5 17 19.5H6.5C5.4 19.5 4.5 18.6 4.5 17.5Z",
    line=("M15.5 8.5H19.5V18C19.5 18.8 18.8 19.5 18 19.5H17", rect(7, 7, 6, 4, 0.6), "M7 14H13", "M7 16.8H11"),
)

# --- Trust ----------------------------------------------------------------
CERTIFICATE = drawn(
    fill=circ(12, 10, 5.5),
    line=(
        circ(12, 10, 2.3),
        poly(9.2, 14.8, 8.3, 20.5, 10.5, 19.3, 11.6, 21),
        poly(14.8, 14.8, 15.7, 20.5, 13.5, 19.3, 12.4, 21),
    ),
    small=drawn(fill=circ(12, 9.5, 5.5), line="M9.5 14.5L8.5 20.5M14.5 14.5L15.5 20.5"),
)
KEY = drawn(
    fill=circ(8, 12, 4),
    line=("M12 12H20", "M17.5 12V15", "M15 12V14.2"),
    dot=circ(7.2, 12, 1.1),
)

# --- System files -----------------------------------------------------------
LAUNCHER = drawn(
    fill=rect(3.5, 7.5, 13, 13, 2.2),
    line=("M10 14L19.5 4.5", poly(14.5, 4.5, 19.5, 4.5, 19.5, 9.5)),
)
# Binary: an unreadable rhythm of bits.
BINARY = drawn(
    line=("M4.5 7H8.5M15.5 7H19.5", "M8.5 12H15.5", "M4.5 17H8.5M11.5 17H15.5"),
    dot=(circ(12, 7, 1.2), circ(5.5, 12, 1.2), circ(18.5, 12, 1.2), circ(18.5, 17, 1.2)),
    small=drawn(
        line=("M5 7.5H10", "M14 12H19", "M5 16.5H10"), dot=(circ(17, 7.5, 1.6), circ(7, 12, 1.6), circ(17, 16.5, 1.6))
    ),
)
# Unknown: a dashed outline, contents unresolved.
UNKNOWN = drawn(
    line=tuple(arc(12, 12, 7.5, a, a + 26) for a in range(-77, 283, 45)),
    dot=circ(12, 12, 1.4),
)
