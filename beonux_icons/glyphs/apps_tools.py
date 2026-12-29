"""Desktop utilities, productivity, internet, media and graphics apps."""

from dataclasses import replace

from .base import arc, circ, drawn, poly, rect

# --- Accessories -------------------------------------------------------
CALCULATOR = drawn(
    fill=rect(6, 3.5, 12, 17, 2.5),
    line=rect(8.5, 6, 7, 3.5, 1),
    dot=tuple(circ(x, y, 1) for y in (13, 16.8) for x in (9.3, 12, 14.7)),
    small=drawn(fill=rect(6, 3.5, 12, 17, 2.5), line=("M9 7.5H15", "M9 13H15M9 16.5H15")),
)
CHARACTER_MAP = drawn(
    fill=(rect(3.5, 3.5, 12, 12, 2), rect(10.5, 10.5, 10, 10, 2.2)),
    line=(
        "M3.5 9.5H10.5M9.5 3.5V10.5",
        "M15.5 12.4L16.4 14.6L18.6 15.5L16.4 16.4L15.5 18.6L14.6 16.4L12.4 15.5L14.6 14.6Z",
    ),
)
CLIPBOARD = drawn(
    fill=rect(5.5, 5, 13, 15.5, 2.5),
    line=(rect(9, 3.5, 6, 3.5, 1.2), "M8.5 11H15.5M8.5 14.5H13.5"),
)
DICTIONARY = drawn(
    fill=rect(5.5, 3.5, 13, 17, 2),
    line=("M8.5 3.5V20.5", poly(12, 3.5, 12, 9.5, 13.75, 8, 15.5, 9.5, 15.5, 3.5)),
)
BOOK_OPEN = drawn(
    fill="M12 6.5C10 5 7.2 4.6 4 5.3V18.3C7.2 17.6 10 18 12 19.5C14 18 16.8 17.6 20 18.3V5.3C16.8 4.6 14 5 12 6.5Z",
    line="M12 6.5V19.5",
)
DOCUMENT_VIEWER = drawn(
    fill=(rect(4.5, 3.5, 12, 16, 2), circ(15.5, 15, 3.3)),
    line=("M7.5 7.5H13.5M7.5 10.5H11.5", "M17.9 17.4L20.3 19.8"),
)
TEXT_EDITOR = drawn(
    fill=rect(4.5, 3.5, 11, 16, 2),
    line=("M7.5 7.5H12.5M7.5 10.5H11", "M18.4 9.6L20.4 11.6L13.9 18.1L11.2 18.8L11.9 16.1Z"),
)
NOTES = drawn(
    fill="M7 4.5H17C18.1 4.5 19 5.4 19 6.5V14L13.5 19.5H7C5.9 19.5 5 18.6 5 17.5V6.5C5 5.4 5.9 4.5 7 4.5Z",
    line=(poly(13.5, 19.5, 13.5, 14, 19, 14), "M8.5 8.5H15.5M8.5 11.5H13"),
)
TODO = drawn(
    line=(
        poly(4.5, 7.2, 6.2, 8.9, 9, 5.8),
        "M12 7.5H19.5",
        poly(4.5, 12.2, 6.2, 13.9, 9, 10.8),
        "M12 12.5H19.5",
        circ(6.8, 17.5, 1.8),
        "M12 17.5H17",
    ),
)
CONTACTS = drawn(
    fill=rect(3.5, 5, 17, 14, 2.5),
    line=(
        circ(9, 10.5, 2),
        "M5.8 16.2C6.3 14.6 7.5 13.7 9 13.7C10.5 13.7 11.7 14.6 12.2 16.2",
        "M14.5 10H17.5M14.5 13.5H17.5",
    ),
)
CALENDAR = drawn(
    fill=rect(4, 5, 16, 15, 2.5),
    line=("M4 9.5H20", "M8.5 3.5V6.5M15.5 3.5V6.5"),
    dot=rect(13, 13, 3.5, 3.5, 0.8),
)
CLOCK = drawn(fill=circ(12, 12, 8), line=poly(12, 7.5, 12, 12, 15, 14))
STOPWATCH = drawn(
    fill=circ(12, 13.5, 7),
    line=("M10 3.5H14", "M12 3.5V6.5", "M12 13.5L14.6 10.9", "M17.4 7.2L18.6 6"),
)
HOURGLASS = drawn(
    fill="M8 3.8C8 8 12 9.6 12 12C12 14.4 8 16 8 20.2H16C16 16 12 14.4 12 12C12 9.6 16 8 16 3.8Z",
    line="M6.5 3.8H17.5M6.5 20.2H17.5",
    dot="M9.6 18.6C10.2 17 11.3 16.2 12 16.2C12.7 16.2 13.8 17 14.4 18.6Z",
)
RESTORE = drawn(
    line=(
        arc(12.5, 12.5, 7, 180, 500),
        poly(3.6, 10.4, 5.5, 12.7, 7.8, 10.6),
        poly(12.5, 8.5, 12.5, 12.5, 15, 14),
    ),
)
WEATHER = drawn(
    fill="M8 19.5H16.8C18.9 19.5 20.5 17.9 20.5 15.9C20.5 13.9 18.9 12.4 17 12.4C16.4 10.4 14.6 9 12.5 9C10 9 8 11 8 13.5C6.3 13.5 5 14.8 5 16.5C5 18.2 6.3 19.5 8 19.5Z",
    line=(arc(8.5, 8.8, 3, 105, 340), "M8.5 3.5V4.3M4 5L4.6 5.6M3.5 9.3H4.3"),
    small=drawn(
        fill="M8 19.5H16.8C18.9 19.5 20.5 17.9 20.5 15.9C20.5 13.9 18.9 12.4 17 12.4C16.4 10.4 14.6 9 12.5 9C10 9 8 11 8 13.5C6.3 13.5 5 14.8 5 16.5C5 18.2 6.3 19.5 8 19.5Z",
        line=arc(8.5, 8.8, 3.2, 105, 340),
    ),
)
CUP = drawn(
    fill="M5.5 9H16V14C16 17 13.8 19.5 10.75 19.5C7.7 19.5 5.5 17 5.5 14Z",
    line=(
        "M16 10.5H17.3C18.8 10.5 19.8 11.6 19.8 13C19.8 14.4 18.8 15.5 17.3 15.5H16",
        "M8.5 3.8C7.8 4.8 9.2 5.8 8.5 6.8",
        "M12.5 3.8C11.8 4.8 13.2 5.8 12.5 6.8",
    ),
)
ARCHIVE = drawn(
    fill=(rect(3.5, 4.5, 17, 4.5, 1.5), "M5 9H19V17.5C19 18.6 18.1 19.5 17 19.5H7C5.9 19.5 5 18.6 5 17.5Z"),
    line="M10 12.5H14",
)
DISK_USAGE = drawn(
    fill=circ(12, 12, 8),
    line="M12 12L18.9 16",
    dot="M12 12V4A8 8 0 0 1 19.73 9.93Z",
)
COLOUR_PICKER = drawn(
    fill="M14.2 6.6L17.4 9.8L9.3 17.9L6 18.6L6.7 15.3Z",
    line=("M15.8 5L17 3.8C17.8 3 19.2 3 20 3.8C20.8 4.6 20.8 6 20 6.8L18.9 7.9", "M13.2 5.6L18.4 10.8"),
    dot=circ(4.6, 20, 0.9),
)
RULER = drawn(
    fill="M3.5 16.5L16.5 3.5L20.5 7.5L7.5 20.5Z",
    line="M7.8 12.2L9.6 14M10.6 9.4L11.9 10.7M13.4 6.6L15.2 8.4",
)
SCREENSHOT = drawn(
    fill=circ(12, 12, 3.4),
    line=(
        "M4 8.5V6C4 4.9 4.9 4 6 4H8.5",
        "M15.5 4H18C19.1 4 20 4.9 20 6V8.5",
        "M20 15.5V18C20 19.1 19.1 20 18 20H15.5",
        "M8.5 20H6C4.9 20 4 19.1 4 18V15.5",
    ),
)
CAMERA = drawn(
    fill=rect(3.5, 7, 17, 12, 2.5),
    line=(poly(8.5, 7, 9.8, 4.8, 14.2, 4.8, 15.5, 7), circ(12, 13, 3.3)),
    dot=circ(17.2, 9.8, 0.8),
)
PAINT_PALETTE = drawn(
    fill="M12 4C7.3 4 3.8 7.6 3.8 12C3.8 16.4 7.3 20 11.6 20C13 20 13.6 19 13 17.8C12.4 16.6 13.2 15.5 14.5 15.5H16.5C18.6 15.5 20.2 13.9 20.2 11.8C20.2 7.5 16.5 4 12 4Z",
    dot=(circ(7.8, 11.5, 1.2), circ(9.8, 7.8, 1.2), circ(14, 7.4, 1.2), circ(16.8, 10.6, 1.2)),
)
FONT = drawn(
    line=(
        "M9.5 4.5C11 4.5 12 5.3 12 6.8V17.2C12 18.7 11 19.5 9.5 19.5",
        "M14.5 4.5C13 4.5 12 5.3 12 6.8M14.5 19.5C13 19.5 12 18.7 12 17.2",
        "M3.5 9.5H8M16 9.5H20.5M3.5 16.5H8M16 16.5H20.5",
    ),
)
HELP = drawn(
    fill=circ(12, 12, 8),
    line=(circ(12, 12, 3.5), "M6.3 6.3L9.5 9.5M14.5 14.5L17.7 17.7M17.7 6.3L14.5 9.5M9.5 14.5L6.3 17.7"),
)
KEY = drawn(
    fill=circ(8.5, 8.5, 4.5),
    line=("M11.7 11.7L19.5 19.5", "M16.4 16.4L14.4 18.4M18.6 18.6L17.2 20"),
    dot=circ(7.5, 7.5, 1.2),
)
PASSWORD = drawn(
    fill=rect(3, 8, 18, 8, 3),
    dot=tuple(circ(x, 12, 1.2) for x in (7, 10.3, 13.7, 17)),
)

# --- Internet ----------------------------------------------------------
GLOBE = drawn(
    fill=circ(12, 12, 8),
    line=("M4 12H20", "M12 4C9.4 6.4 9.4 17.6 12 20", "M12 4C14.6 6.4 14.6 17.6 12 20"),
)
DESK_GLOBE = drawn(
    fill=circ(12, 10, 6.3),
    line=("M5.4 14.8A8.6 8.6 0 0 0 18.6 14.8", "M12 18.6V20.5M8.5 20.5H15.5", "M12 3.7C10 5.5 10 14.5 12 16.3"),
)
MAP = drawn(
    fill="M3.5 6.5L9 4.5L15 6.5L20.5 4.5V17.5L15 19.5L9 17.5L3.5 19.5Z",
    line="M9 4.5V17.5M15 6.5V19.5",
)
MAIL = drawn(fill=rect(3.5, 6, 17, 12.5, 2.5), line=poly(4.2, 7.2, 12, 13, 19.8, 7.2))
NEWSPAPER = drawn(
    fill=rect(3.5, 4.5, 14, 15, 2),
    line=(
        "M17.5 8.5H18.5C19.6 8.5 20.5 9.4 20.5 10.5V17.5C20.5 18.6 19.6 19.5 18.5 19.5H17",
        rect(6.5, 7.5, 4, 4, 0.8),
        "M13 8H14.5M13 11H14.5M6.5 15.5H14.5",
    ),
)
PHONE = drawn(
    fill="M7.6 4.4L9.8 4.2L11.3 8L9.5 9.7C10.4 11.6 12.4 13.6 14.3 14.5L16 12.7L19.8 14.2L19.6 16.4C19.4 18 18.1 19.3 16.5 19.3C10.4 18.9 5.1 13.6 4.7 7.5C4.7 5.9 6 4.6 7.6 4.4Z",
)
MAGNET = drawn(
    fill="M5 4.5H9V12A3 3 0 0 0 15 12V4.5H19V12A7 7 0 0 1 5 12Z",
    line="M5 8H9M15 8H19",
)
PULSE_LINK = drawn(
    line=(circ(5.5, 12, 2), circ(18.5, 12, 2), poly(7.5, 12, 9.3, 12, 10.8, 8.5, 13.2, 15.5, 14.7, 12, 16.5, 12)),
)
BACKUP = drawn(
    fill=rect(4, 12.5, 16, 7, 2),
    line=("M12 3.5V10.5", poly(8.8, 7.5, 12, 10.7, 15.2, 7.5)),
    dot=circ(16.5, 16, 1),
)
STORE_BAG = drawn(
    fill="M5 8.5H19L18 18.6C17.9 19.7 17 20.5 15.9 20.5H8.1C7 20.5 6.1 19.7 6 18.6Z",
    line="M9 11V7A3 3 0 0 1 15 7V11",
)
GIT = drawn(
    line=(circ(7, 6, 2), circ(7, 18, 2), circ(17, 7.5, 2), "M7 8V16", "M17 9.5C17 13.5 7 12 7 16"),
)
DIFF = drawn(
    fill=(rect(3.5, 4.5, 6.5, 15, 1.8), rect(14, 4.5, 6.5, 15, 1.8)),
    line=("M10 9C12 9 12 13 14 13", "M10 15H14"),
)
HEX = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line="M6.8 9H9.2M10.8 9H13.2M14.8 9H17.2M6.8 12H9.2M10.8 12H13.2M14.8 12H17.2M6.8 15H9.2M10.8 15H13.2",
    small=drawn(fill=rect(3.5, 4.5, 17, 15, 2.5), line="M7 9.5H11M13 9.5H17M7 14H11M13 14H15"),
)
DEV_BOOK = drawn(
    fill=rect(5.5, 3.5, 13, 17, 2),
    line=("M8.5 3.5V20.5", poly(12.4, 9.5, 10.9, 12, 12.4, 14.5), poly(14.6, 9.5, 16.1, 12, 14.6, 14.5)),
)

# --- Media -------------------------------------------------------------
MUSIC = drawn(
    fill=(circ(7.5, 17, 2.3), circ(16, 15, 2.3)),
    line=("M9.8 17V6.6L18.3 4.6V15",),
)
VIDEO = drawn(fill=rect(3.5, 5, 17, 14, 3), line=poly(10, 9, 15.2, 12, 10, 15, closed=True))
VIDEO_EDITOR = drawn(
    fill=rect(4, 10.5, 16, 9.5, 2),
    line=("M4 10.5V9.5L18.4 5.4L19.3 8.3L4.9 12.4", "M8.6 8.2L10.6 11M13.4 6.8L15.4 9.6"),
)
EQUALIZER = drawn(
    fill=(circ(7, 14, 1.9), circ(12, 8, 1.9), circ(17, 12, 1.9)),
    line="M7 4.5V12.1M7 15.9V19.5M12 4.5V6.1M12 9.9V19.5M17 4.5V10.1M17 13.9V19.5",
)
CONVERT = drawn(
    line=(
        "M5 8.5H18.5",
        poly(15.5, 5.5, 18.5, 8.5, 15.5, 11.5),
        "M19 15.5H5.5",
        poly(8.5, 12.5, 5.5, 15.5, 8.5, 18.5),
    ),
)
PODCAST = drawn(
    line=(
        arc(12, 10, 4, 135, 225),
        arc(12, 10, 4, -45, 45),
        arc(12, 10, 7.5, 140, 220),
        arc(12, 10, 7.5, -40, 40),
        "M12 13.5V20",
    ),
    dot=circ(12, 10, 1.4),
)
SUBTITLES = drawn(fill=rect(3.5, 5, 17, 14, 2.5), line="M7 13.5H17M9 16.5H15")
PHOTO = drawn(
    fill=rect(3.5, 5, 17, 14, 2.5),
    line="M3.8 16.8L9 11.5L13 15.5L15.5 13L20.2 17.4",
    dot=circ(15.5, 9.3, 1.4),
)
PHOTO_STACK = drawn(
    fill=rect(3.5, 7.5, 14, 12, 2),
    line=("M7 4.5H18.5C19.6 4.5 20.5 5.4 20.5 6.5V15.5", "M3.8 17.5L8 13.2L11.2 16.4L12.8 14.8L17.2 18.8"),
    dot=circ(13.5, 11, 1.2),
)
POWER_STATS = drawn(
    line=("M4.5 4.5V19.5H19.5", poly(7.5, 8, 11, 10.5, 14, 10, 18.5, 15.5)),
    dot=(circ(7.5, 8, 1.2), circ(18.5, 15.5, 1.2)),
)

# --- 16 and 24 px drawings: one bold idea each ---------------------------
CAMERA = replace(CAMERA, small=drawn(fill=rect(3.5, 7, 17, 12, 2.5), line=circ(12, 13, 3.5)))
CHARACTER_MAP = replace(
    CHARACTER_MAP,
    small=drawn(
        fill=rect(4, 4, 16, 16, 3), line="M12 7.5L13.4 10.6L16.5 12L13.4 13.4L12 16.5L10.6 13.4L7.5 12L10.6 10.6Z"
    ),
)
CLIPBOARD = replace(
    CLIPBOARD, small=drawn(fill=rect(5.5, 5, 13, 15.5, 2.5), line=(rect(9, 3.5, 6, 3.5, 1.2), "M9 12.5H15"))
)
DICTIONARY = replace(DICTIONARY, small=drawn(fill=rect(5.5, 3.5, 13, 17, 2), line="M9 3.5V20.5"))
DOCUMENT_VIEWER = replace(
    DOCUMENT_VIEWER, small=drawn(fill=(rect(4.5, 3.5, 11.5, 15.5, 2), circ(15.5, 15, 3.6)), line="M18.1 17.6L20.3 19.8")
)
TEXT_EDITOR = replace(TEXT_EDITOR, small=drawn(fill=rect(4.5, 3.5, 11, 16, 2), line=TEXT_EDITOR.line[1]))
NOTES = replace(NOTES, small=drawn(fill=NOTES.fill, line=NOTES.line[0]))
TODO = replace(
    TODO,
    small=drawn(line=(poly(4, 8, 6, 10, 9.5, 6.2), "M12.5 8H20", poly(4, 15.5, 6, 17.5, 9.5, 13.7), "M12.5 15.5H20")),
)
CONTACTS = replace(
    CONTACTS, small=drawn(fill=rect(3.5, 5, 17, 14, 2.5), line=(circ(9.5, 11.5, 2.5), "M14.5 11.5H17.5"))
)
CALENDAR = replace(CALENDAR, small=drawn(fill=CALENDAR.fill, line=CALENDAR.line))
STOPWATCH = replace(STOPWATCH, small=drawn(fill=STOPWATCH.fill, line=("M10 3.5H14M12 3.5V6.5", "M12 13.5L14.6 10.9")))
CUP = replace(CUP, small=drawn(fill=CUP.fill, line=CUP.line[0]))
SCREENSHOT = replace(
    SCREENSHOT, small=drawn(line=("M4 9V4H9", "M15 4H20V9", "M20 15V20H15", "M9 20H4V15"), dot=circ(12, 12, 2.2))
)
PAINT_PALETTE = replace(
    PAINT_PALETTE, small=drawn(fill=PAINT_PALETTE.fill, dot=(circ(8.2, 11.2, 1.4), circ(12.6, 7.8, 1.4)))
)
FONT = replace(FONT, small=drawn(line=FONT.line[:2]))
HELP = replace(
    HELP, small=drawn(fill=circ(12, 12, 8), line=(circ(12, 12, 3.6), "M6.3 6.3L9.4 9.4M14.6 14.6L17.7 17.7"))
)
PASSWORD = replace(PASSWORD, small=drawn(fill=PASSWORD.fill, dot=tuple(circ(x, 12, 1.4) for x in (8, 12, 16))))
GLOBE = replace(
    GLOBE, small=drawn(fill=circ(12, 12, 8), line=("M4 12H20", "M12 4C8.8 6.4 8.8 17.6 12 20C15.2 17.6 15.2 6.4 12 4Z"))
)
DESK_GLOBE = replace(DESK_GLOBE, small=drawn(fill=DESK_GLOBE.fill, line="M12 16.3V20.5M8.5 20.5H15.5"))
NEWSPAPER = replace(NEWSPAPER, small=drawn(fill=NEWSPAPER.fill, line=(NEWSPAPER.line[0], "M7 9.5H14M7 14H14")))
MAGNET = replace(MAGNET, small=drawn(fill=MAGNET.fill))
PULSE_LINK = replace(PULSE_LINK, small=drawn(line=poly(3.5, 12, 7.5, 12, 10, 6.5, 14, 17.5, 16.5, 12, 20.5, 12)))
DIFF = replace(DIFF, small=drawn(fill=DIFF.fill, line="M10 12H14"))
DEV_BOOK = replace(
    DEV_BOOK, small=drawn(fill=DEV_BOOK.fill, line=(poly(11, 9, 9.5, 12, 11, 15), poly(14, 9, 15.5, 12, 14, 15)))
)
VIDEO = replace(VIDEO, small=drawn(fill=VIDEO.fill, line=poly(9.5, 8.5, 16, 12, 9.5, 15.5, closed=True)))
VIDEO_EDITOR = replace(VIDEO_EDITOR, small=drawn(fill=VIDEO_EDITOR.fill, line=VIDEO_EDITOR.line[0]))
EQUALIZER = replace(
    EQUALIZER,
    small=drawn(fill=(circ(8, 14, 2.2), circ(16, 9, 2.2)), line="M8 4.5V11.8M8 16.2V19.5M16 4.5V6.8M16 11.2V19.5"),
)
PODCAST = replace(
    PODCAST,
    small=drawn(line=(arc(12, 10, 6, 130, 230), arc(12, 10, 6, -50, 50), "M12 13.5V20"), dot=circ(12, 10, 1.4)),
)
PHOTO = replace(PHOTO, small=drawn(fill=PHOTO.fill, line="M3.8 16.8L9.5 11L15 16.5", dot=circ(15.5, 9.5, 1.4)))
PHOTO_STACK = replace(
    PHOTO_STACK, small=drawn(fill=PHOTO_STACK.fill, line=(PHOTO_STACK.line[0], "M3.8 17.5L8.5 12.8L13 17.3"))
)
