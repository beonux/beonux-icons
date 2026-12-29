"""Device glyphs: hardware as a plate-less satin-silver object.

Drawn on the 24 grid, weighed against ``core.SECURITY``. Every closed
shape in ``fill`` is the object's BODY (filled silver, graphite edge,
later shapes sit on top of earlier ones); open ``line`` is graphite
detail; LEDs and buttons are ``dot``. A device drawn with lines only
renders as bare wire, so each one carries at least one body.
"""

from .base import arc, circ, drawn, poly, rect

# --- Storage ------------------------------------------------------------
# A drive is a landscape slab with a status LED and a vent groove.
DRIVE_HARDDISK = drawn(
    fill=rect(3.5, 7.5, 17, 9, 2.2),
    line=("M6.5 13.5H12.5", circ(15.5, 12, 1.9)),
    dot=circ(6.8, 10.3, 0.8),
    small=drawn(fill=rect(3.5, 7.5, 17, 9, 2.2), line="M6.5 12H12.5", dot=circ(16.5, 12, 1)),
)
# Solid state: a slim slab carrying a row of memory chips.
DRIVE_SSD = drawn(
    fill=rect(3.5, 8.5, 17, 7, 1.6),
    line=(rect(6, 10.5, 3, 3, 0.6), rect(10.5, 10.5, 3, 3, 0.6), "M16 11.5H18M16 13H18"),
)
# Removable drive: a standing enclosure trailing its cable.
DRIVE_REMOVABLE = drawn(
    fill=rect(5.5, 3.5, 10, 13, 2.2),
    line=("M10.5 16.5V18.5C10.5 19.6 11.4 20.5 12.5 20.5H18.5", "M8.5 7H12.5"),
    dot=circ(12.5, 13.5, 0.8),
)
# USB stick: a long key with its open plug at the top.
MEDIA_USB = drawn(
    fill=(rect(9, 3.5, 6, 6, 0.8), rect(7.5, 9.5, 9, 11, 2.2)),
    line="M10.8 6H11.2M12.8 6H13.2",
    dot=circ(12, 15, 1),
)
# Memory card: a portrait card with a clipped corner and contact fingers.
MEDIA_FLASH = drawn(
    fill="M9.5 3.5H16.5C17.6 3.5 18.5 4.4 18.5 5.5V18.5C18.5 19.6 17.6 20.5 16.5 20.5H7.5"
    "C6.4 20.5 5.5 19.6 5.5 18.5V7.5Z",
    line="M10 6V8.5M12.5 6V8.5M15 6V8.5",
)
# Floppy: square sleeve, metal shutter at the top, label window below.
MEDIA_FLOPPY = drawn(
    fill="M6 4H16.5L20 7.5V18C20 19.1 19.1 20 18 20H6C4.9 20 4 19.1 4 18V6C4 4.9 4.9 4 6 4Z",
    line=(poly(8, 4, 8, 8.5, 15, 8.5, 15, 4), "M7.5 20V14C7.5 13.4 7.9 13 8.5 13H15.5C16.1 13 16.5 13.4 16.5 14V20"),
)
# Optical disc: rim, hub and one sweep of light.
MEDIA_OPTICAL = drawn(
    fill=circ(12, 12, 8.5),
    line=(circ(12, 12, 2.3), arc(12, 12, 5.4, 200, 250)),
)
# Optical drive: a slab whose tray holds a disc.
DRIVE_OPTICAL = drawn(
    fill=("M6 13A6.5 6.5 0 1 1 18 13Z", rect(3.5, 13, 17, 6.5, 2)),
    line=(circ(12, 10.5, 1.6), "M14.5 16.3H17.5"),
)
# Several drives stacked: three slabs, each with its LED.
DRIVE_MULTIDISK = drawn(
    fill=(rect(4.5, 3.5, 15, 5, 1.4), rect(4.5, 9.5, 15, 5, 1.4), rect(4.5, 15.5, 15, 5, 1.4)),
    dot=(circ(16.5, 6, 0.8), circ(16.5, 12, 0.8), circ(16.5, 18, 0.8)),
)
# Tape cassette: body, two reels and the tape window between them.
MEDIA_TAPE = drawn(
    fill=rect(3.5, 5.5, 17, 13, 2.2),
    line=(circ(8.5, 11, 1.8), circ(15.5, 11, 1.8), "M10.3 11H13.7", poly(7, 18.5, 8, 15.5, 16, 15.5, 17, 18.5)),
)

# --- Input ------------------------------------------------------------
INPUT_MOUSE = drawn(
    fill="M6.5 9.5A5.5 5.5 0 0 1 17.5 9.5V14.5A5.5 5.5 0 0 1 6.5 14.5Z",
    line=("M6.5 10H17.5", "M12 4V10", "M12 6.5V7.5"),
)
INPUT_KEYBOARD = drawn(
    fill=rect(3, 6.5, 18, 11, 2.2),
    line="M9 14.5H15",
    dot=(
        circ(6.5, 9.8, 0.8),
        circ(9.5, 9.8, 0.8),
        circ(12.5, 9.8, 0.8),
        circ(15.5, 9.8, 0.8),
        circ(17.5, 12.5, 0.8),
        circ(6.5, 12.5, 0.8),
    ),
    small=drawn(fill=rect(3, 6.5, 18, 11, 2.2), line=("M6.5 10H17.5", "M9 14H15")),
)
INPUT_TOUCHPAD = drawn(
    fill=rect(4, 4.5, 16, 15, 2.2),
    line=("M4 15H20", "M12 15V19.5"),
)
# Pen tablet: the active area and a stylus resting across it.
INPUT_TABLET = drawn(
    fill=(rect(3.5, 6.5, 14, 14, 2.2), "M14.3 14.8L19.4 4.6A1 1 0 0 1 21.2 5.5L16.1 15.7L14.2 16.7Z"),
    line=rect(6.5, 9.5, 6.5, 8, 0.8),
)
INPUT_GAMING = drawn(
    fill="M8 7H16A5 5 0 0 1 21 12L20.5 15.5A2.6 2.6 0 0 1 16 17L14.5 15.5H9.5L8 17A2.6 2.6 0 0 1 3.5 15.5L3 12"
    "A5 5 0 0 1 8 7Z",
    line="M8 9.8V13.2M6.3 11.5H9.7",
    dot=(circ(16, 10.3, 0.9), circ(17.8, 12.5, 0.9)),
)
INPUT_DIALPAD = drawn(
    fill=rect(4, 3, 16, 18, 2.5),
    dot=tuple(circ(8 + 4 * (i % 3), 6.5 + 3.7 * (i // 3), 1.1) for i in range(12) if i not in (9, 11)),
    small=drawn(
        fill=rect(4, 3, 16, 18, 2.5), dot=tuple(circ(8 + 4 * (i % 3), 7.5 + 4.5 * (i // 3), 1.3) for i in range(9))
    ),
)

# --- Capture ----------------------------------------------------------
CAMERA_PHOTO = drawn(
    fill="M5.5 7.5H8L9.5 5H14.5L16 7.5H18.5C19.6 7.5 20.5 8.4 20.5 9.5V17.5C20.5 18.6 19.6 19.5 18.5 19.5"
    "H5.5C4.4 19.5 3.5 18.6 3.5 17.5V9.5C3.5 8.4 4.4 7.5 5.5 7.5Z",
    line=circ(12, 13.2, 3.4),
    dot=circ(17.3, 10.4, 0.8),
)
CAMERA_VIDEO = drawn(
    fill=(rect(3, 7, 12.5, 10, 2.2), poly(15.5, 10.5, 21, 7.5, 21, 16.5, 15.5, 13.5, closed=True)),
    dot=circ(6.5, 10.3, 0.9),
)
CAMERA_WEB = drawn(
    fill=(circ(12, 10, 6.5), rect(11, 16.5, 2, 2.5, 0.4), rect(8, 19, 8, 1.8, 0.9)),
    line=circ(12, 10, 2.4),
)
SCANNER = drawn(
    fill=("M4.5 11L18.6 5C19.3 4.7 20 5.2 20 6V7.5L6.5 11.5Z", rect(3.5, 11.5, 17, 7.5, 2)),
    line="M6.5 15.2H17.5",
)
PRINTER = drawn(
    fill=(rect(7.5, 4.5, 9, 4.5, 0.6), rect(3.5, 9, 17, 7.5, 2.2), rect(7.5, 16.5, 9, 3.5, 0.6)),
    line="M6.5 13.5H17.5",
    dot=circ(17.3, 11.8, 0.8),
)

# --- Computers and handhelds -------------------------------------------
VIDEO_DISPLAY = drawn(
    fill=(rect(3, 4.5, 18, 12, 2.2), "M10.5 16.5H13.5L14.3 19H9.7Z", rect(8, 19, 8, 1.5, 0.75)),
    line="M5.5 14H18.5",
)
COMPUTER = drawn(
    fill=rect(7, 3.5, 10, 17, 2.2),
    line=("M9.5 7H14.5", "M9.5 9.5H14.5", circ(12, 15.5, 1.6)),
)
COMPUTER_LAPTOP = drawn(
    fill=(rect(5, 5, 14, 10, 1.8), "M4.2 15H19.8L21.2 18.5H2.8Z"),
    line=rect(6.8, 6.8, 10.4, 6.4, 0.8),
)
PHONE = drawn(
    fill=rect(7, 3, 10, 18, 2.5),
    line=("M10.5 5.8H13.5", "M10.5 18H13.5"),
)
EBOOK_READER = drawn(
    fill=rect(5.5, 3.5, 13, 17, 2.2),
    line=("M8.5 7H15.5", "M8.5 9.5H15.5", "M8.5 12H15.5", "M8.5 14.5H13"),
    dot=circ(12, 17.8, 0.8),
)
MULTIMEDIA_PLAYER = drawn(
    fill=rect(6.5, 3, 11, 18, 2.5),
    line=(rect(8.5, 5, 7, 6, 1), circ(12, 16, 2.6)),
    dot=circ(12, 16, 0.8),
)

# --- Audio --------------------------------------------------------------
AUDIO_HEADPHONES = drawn(
    fill=(
        "M4.5 13V12A7.5 7.5 0 0 1 19.5 12V13H17.5V12A5.5 5.5 0 0 0 6.5 12V13Z",
        rect(4, 13, 4, 7, 1.6),
        rect(16, 13, 4, 7, 1.6),
    ),
)
AUDIO_HEADSET = drawn(
    fill=(
        "M4.5 11V10A7.5 7.5 0 0 1 19.5 10V11H17.5V10A5.5 5.5 0 0 0 6.5 10V11Z",
        rect(4, 11, 4, 7, 1.6),
        rect(16, 11, 4, 7, 1.6),
    ),
    line="M6 18V18.5C6 19.6 6.9 20.5 8 20.5H11",
    dot=circ(12.3, 20.5, 1),
)
AUDIO_SPEAKERS = drawn(
    fill=rect(6, 3, 12, 18, 2.5),
    line=(circ(12, 14.5, 3.3), circ(12, 7.5, 1.4)),
    dot=circ(12, 14.5, 0.9),
)
AUDIO_CARD = drawn(
    fill=(rect(3.5, 5.5, 17, 10, 1.6), rect(6.5, 15.5, 8, 3, 0.6)),
    line=(circ(9, 10.5, 1.8), circ(15, 10.5, 1.8), "M8 18.5V16.8M10.5 18.5V16.8M13 18.5V16.8"),
)

# --- Network ------------------------------------------------------------
MODEM = drawn(
    fill=(rect(15.5, 4, 1.8, 8.5, 0.9), rect(3.5, 12.5, 17, 7, 2)),
    line="M14.5 16H17.5",
    dot=(circ(6.8, 16, 0.8), circ(9.5, 16, 0.8)),
)

# --- Power ----------------------------------------------------------------
AC_ADAPTER = drawn(
    fill=(rect(8.7, 3.5, 1.6, 4, 0.6), rect(13.7, 3.5, 1.6, 4, 0.6), rect(6.5, 7.5, 11, 8, 2.2)),
    line="M12 15.5V17.5C12 19.2 13.3 20.5 15 20.5H18",
)
UPS = drawn(
    fill=rect(6, 3.5, 12, 17, 2.2),
    line=poly(12.8, 6.5, 9.5, 12, 14.5, 12, 11.2, 17.5),
)
