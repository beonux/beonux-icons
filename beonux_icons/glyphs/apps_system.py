"""System tools and settings panels (Ceramic apps and settings categories).

Screens share one keyline (``screen``): a 17 x 12 landscape body on a
short stand, so display, wallpaper, workspaces and the rest read as one
family on the dock and differ only by what the screen shows.
"""

from dataclasses import replace

from .base import arc, circ, drawn, poly, rect
from .core import SYM

__all__ = ["screen"]

STAND = "M12 16.5V19.5M8.5 19.5H15.5"
BODY = rect(3.5, 4.5, 17, 12, 2.5)


def screen(line=(), fill=(), dot=(), small=None):
    """A monitor with content: the base of every screen glyph."""

    def tup(value):
        return (value,) if isinstance(value, str) else tuple(value)

    return drawn(fill=(BODY, *tup(fill)), line=(STAND, *tup(line)), dot=dot, small=small)


PLAIN_SCREEN = screen()

# --- Screens -----------------------------------------------------------
DISPLAY = screen(line="M14.5 7.5L17.5 10.5", small=PLAIN_SCREEN)
SCREENSAVER = screen(line="M13.8 7.4A3.4 3.4 0 1 0 16.6 12.3A2.8 2.8 0 0 1 13.8 7.4Z", dot=circ(8.2, 8.6, 0.9))
WALLPAPER = screen(line="M3.8 14.2L8.5 9.8L12 13.2L14 11.4L18 14.8", dot=circ(15.8, 8, 1.2))
VIRTUAL_MACHINE = screen(line=(rect(8, 7.5, 8, 6, 1.2), "M8 10H16"))
REMOTE_DESKTOP = screen(line=("M9 12.5L15.5 7.5", poly(10.8, 7.4, 15.5, 7.5, 14.9, 11.6)))
SCREEN_RECORDER = screen(line=circ(12, 10.5, 3), dot=circ(12, 10.5, 1.3))
LOCK_SCREEN = screen(line=(rect(9, 10, 6, 4, 1), "M10.3 10V8.9A1.7 1.7 0 0 1 13.7 8.9V10"))
HOT_CORNERS = screen(line=("M3.8 9A4.5 4.5 0 0 0 8 4.8", "M20.2 12A4.5 4.5 0 0 0 16 16.2"))
SYSTEM_MONITOR = screen(
    line=poly(6, 11, 8.5, 11, 10, 7.8, 13, 13.8, 14.5, 10.5, 18, 10.5),
)
WORKSPACES = screen(line="M12 4.5V16.5M3.5 10.5H20.5")


# --- System tools ------------------------------------------------------
LOG = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line="M10 9H17M10 12.5H17M10 16H14.5",
    dot=(circ(7, 9, 1), circ(7, 12.5, 1), circ(7, 16, 1)),
)
CLEANER = drawn(
    fill="M9.6 10.4L14.6 14.4L13.3 16.6C12 18.9 9.2 20.2 5.5 20.5C6.6 17.7 6.8 15 7.8 12.6Z",
    line=("M18.5 3.5L12.1 12.4", "M9.4 17.4L11.2 15"),
)
BOOT_MENU = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line=(rect(6.5, 7.5, 11, 3.5, 1.2), "M7.5 14.5H16.5M7.5 17H12.5"),
)
PACKAGE = drawn(
    fill=poly(12, 3.5, 19.5, 7.5, 19.5, 16.5, 12, 20.5, 4.5, 16.5, 4.5, 7.5, closed=True),
    line=(poly(4.5, 7.5, 12, 11.5, 19.5, 7.5), "M12 11.5V20.5", "M8.2 5.5L15.8 9.6"),
)
BUG = drawn(
    fill="M12 8.5C15 8.5 16.5 11 16.5 14.2C16.5 17.6 14.5 20 12 20C9.5 20 7.5 17.6 7.5 14.2C7.5 11 9 8.5 12 8.5Z",
    line=(
        "M9.6 8.9A2.4 2.4 0 0 1 14.4 8.9",
        "M12 12V20",
        "M7.5 12.5H4.5M16.5 12.5H19.5M7.6 16.2H5M16.4 16.2H19",
        "M10.3 6.8L9 5M13.7 6.8L15 5",
    ),
)
DISKS = drawn(
    fill=rect(3.5, 7, 17, 10, 2.5),
    line="M7 12H12",
    dot=circ(16.5, 12, 1.1),
)
PARTITION = drawn(
    fill=rect(3.5, 8, 17, 8, 2.5),
    line="M10 8V16M15 8V16",
    dot="M10 8V16H6C4.6 16 3.5 14.9 3.5 13.5V10.5C3.5 9.1 4.6 8 6 8Z",
)
DISC = drawn(fill=circ(12, 12, 8), line=(circ(12, 12, 2.2), arc(12, 12, 5.2, 200, 260)))
USB_STICK = drawn(
    fill=rect(7.5, 9, 9, 11.5, 2.2),
    line=(rect(9.5, 3.5, 5, 5.5, 1), "M11 5.8V6.8M13 5.8V6.8"),
    small=drawn(fill=rect(7.5, 9, 9, 11.5, 2.2), line=rect(9.5, 3.5, 5, 5.5, 1)),
)
SCANNER = drawn(
    fill=rect(3.5, 11, 17, 8, 2.5),
    line=("M4.5 9.8L18.5 6", "M7 15H17"),
)
THERMOMETER = drawn(
    fill="M10 6A2 2 0 0 1 14 6V13.6A3.8 3.8 0 1 1 10 13.6Z",
    line=("M12 9V15", "M16.5 7.5H18.5M16.5 10.5H18.5"),
    dot=circ(12, 16.6, 1.4),
)
KEYBOARD = drawn(
    fill=rect(3, 7, 18, 10.5, 2.5),
    line="M8.5 14.5H15.5",
    dot=(*(circ(x, 10.2, 0.85) for x in (6.5, 9.25, 12, 14.75, 17.5)), circ(6.5, 14.5, 0.85), circ(17.5, 14.5, 0.85)),
    small=drawn(fill=rect(3, 7, 18, 10.5, 2.5), line="M8 13.5H16"),
)
SCREEN_KEYBOARD = drawn(
    fill=rect(3.5, 4, 17, 16, 2.5),
    line=("M3.5 11H20.5", "M9 17H15"),
    dot=(circ(7, 14, 0.85), circ(10, 14, 0.85), circ(13, 14, 0.85), circ(16, 14, 0.85)),
)
MOUSE = drawn(fill=rect(7, 3.5, 10, 17, 5), line=("M12 3.5V9", "M7 9H17"))

# --- Settings panels ---------------------------------------------------
USER = drawn(fill=(circ(12, 8.5, 3.5), "M5.5 19.5C5.5 15.6 8.4 13 12 13C15.6 13 18.5 15.6 18.5 19.5Z"))
USERS = drawn(
    fill=(circ(9.5, 9, 3), "M3.5 19.5C3.5 16 6.2 13.5 9.5 13.5C12.8 13.5 15.5 16 15.5 19.5Z"),
    line=("M14.8 6.3A3 3 0 1 1 15.4 11.8", "M17.4 13.8C19.3 14.6 20.5 16.7 20.5 19.5"),
)
ONLINE_ACCOUNTS = drawn(
    fill="M7 18.5H17.5C19.4 18.5 21 16.9 21 15C21 13.2 19.6 11.7 17.8 11.5C17.4 8.4 14.9 6 11.8 6C9 6 6.7 8 6.2 10.6C4.3 11 3 12.6 3 14.6C3 16.8 4.8 18.5 7 18.5Z",
    line=(circ(12, 11.3, 1.8), "M9.2 16.4C9.7 15 10.7 14.3 12 14.3C13.3 14.3 14.3 15 14.8 16.4"),
    small=drawn(
        fill="M7 18.5H17.5C19.4 18.5 21 16.9 21 15C21 13.2 19.6 11.7 17.8 11.5C17.4 8.4 14.9 6 11.8 6C9 6 6.7 8 6.2 10.6C4.3 11 3 12.6 3 14.6C3 16.8 4.8 18.5 7 18.5Z"
    ),
)
ACCESSIBILITY = drawn(
    fill=circ(12, 12, 8.5),
    line=("M7.5 10H16.5", "M12 10V13.5", poly(9.3, 17.3, 12, 13.5, 14.7, 17.3)),
    dot=circ(12, 7, 1.3),
)
PRIVACY = drawn(
    fill="M3.5 12C5.5 8.3 8.5 6.5 12 6.5C15.5 6.5 18.5 8.3 20.5 12C18.5 15.7 15.5 17.5 12 17.5C8.5 17.5 5.5 15.7 3.5 12Z",
    line=(circ(12, 12, 2.4), "M5 19L19 5"),
)
SHARING = drawn(
    fill=(circ(17, 6.5, 2.4), circ(7, 12, 2.4), circ(17, 17.5, 2.4)),
    line="M9.1 10.8L14.9 7.7M9.1 13.2L14.9 16.3",
)
WINDOWS = drawn(
    fill=rect(8.5, 9.5, 12, 10, 2),
    line=(
        "M5.5 14.5C4.4 14.5 3.5 13.6 3.5 12.5V6.5C3.5 5.4 4.4 4.5 5.5 4.5H13.5C14.6 4.5 15.5 5.4 15.5 6.5V9.5",
        "M8.5 12.8H20.5",
    ),
)
LOGIN = drawn(
    line=(
        "M13.5 4.5H18C19.1 4.5 20 5.4 20 6.5V17.5C20 18.6 19.1 19.5 18 19.5H13.5",
        "M4 12H14.5",
        poly(10.8, 8.5, 14.5, 12, 10.8, 15.5),
    ),
)
COLOUR_MIX = drawn(fill=(circ(12, 8.6, 4.3), circ(8.8, 14.2, 4.3), circ(15.2, 14.2, 4.3)))
COOKIE = drawn(
    fill="M20 12A8 8 0 1 1 12 4A3.6 3.6 0 0 0 16 8A3.6 3.6 0 0 0 20 12Z",
    dot=(circ(9, 9.5, 1.1), circ(8.5, 14.5, 1.1), circ(13, 13, 1.1), circ(15, 16.8, 1.1)),
)
STYLESHEET = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line=("M3.5 8.5H20.5", "M7 15.5C8.8 12.2 10.8 16.8 13 13.6C14.6 11.3 16.2 12.5 17 14"),
)
SLIDERS = drawn(
    fill=(circ(15, 7, 1.9), circ(8.5, 12, 1.9), circ(13, 17, 1.9)),
    line="M4.5 7H13.1M16.9 7H19.5M4.5 12H6.6M10.4 12H19.5M4.5 17H11.1M14.9 17H19.5",
)
SHORTCUTS = drawn(
    fill=rect(4, 4, 16, 16, 3.5),
    line=(rect(7, 6.5, 10, 8.5, 1.8), "M7.8 15L5.2 18.6M16.2 15L18.8 18.6"),
    small=drawn(fill=rect(4, 4, 16, 16, 3.5), line=rect(7, 6.5, 10, 8.5, 1.8)),
)
LOCALE = drawn(
    fill=(rect(3.5, 4, 11, 8, 2), rect(9.5, 10.5, 11, 8, 2)),
    line=(poly(6.5, 12, 6.5, 14.8, 9.2, 12), poly(17.5, 18.5, 17.5, 20.5, 15, 18.5), "M12.5 14.5H17.5"),
)
PLUG = drawn(
    fill="M7.5 9.5H16.5V13C16.5 15.5 14.5 17.5 12 17.5C9.5 17.5 7.5 15.5 7.5 13Z",
    line="M10 4.5V9.5M14 4.5V9.5M12 17.5V20.5",
)
MAGNIFIER = drawn(fill=circ(10.5, 10.5, 6), line=("M15 15L19.5 19.5", "M10.5 8V13M8 10.5H13"))
TREE = drawn(
    fill=(rect(3.5, 4, 7, 4.5, 1.2), rect(12, 10, 8.5, 4, 1.2), rect(12, 16, 8.5, 4, 1.2)),
    line="M7 8.5V18H12M7 12H12",
)
SESSION = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line=(
        poly(7, 8, 9.8, 9.8, 7, 11.6, closed=True),
        "M12.5 9.8H17",
        poly(7, 13.4, 9.8, 15.2, 7, 17, closed=True),
        "M12.5 15.2H17",
    ),
)
SERVERS = drawn(
    fill=(rect(4, 4, 16, 7, 2), rect(4, 13, 16, 7, 2)),
    line="M11 7.5H16.5M11 16.5H16.5",
    dot=(circ(7.5, 7.5, 1.1), circ(7.5, 16.5, 1.1)),
)
DEFAULT_APPS = drawn(
    fill=(rect(4.5, 4.5, 6, 6, 1.6), rect(13.5, 4.5, 6, 6, 1.6), rect(4.5, 13.5, 6, 6, 1.6)),
    line=poly(13.8, 16.6, 15.9, 18.7, 19.8, 14.3),
)
BLUETOOTH_OFF = drawn(line=(*SYM["bluetooth"].line, "M5 5L19 19"))
NIGHT_LIGHT = drawn(
    fill="M14.5 4.2A8 8 0 1 0 19.8 15.6A6.6 6.6 0 0 1 14.5 4.2Z",
    dot=circ(18.5, 6.5, 1.1),
)
FIREWALL = drawn(
    fill=rect(3.5, 5.5, 17, 13, 2.2),
    line="M3.5 10H20.5M3.5 14.2H20.5M9 5.5V10M15 5.5V10M12 10V14.2M9 14.2V18.5M15 14.2V18.5",
    small=drawn(fill=rect(3.5, 5.5, 17, 13, 2.2), line="M3.5 12H20.5M12 5.5V12M8 12V18.5M16 12V18.5"),
)

# --- 16 and 24 px drawings: one bold idea each ---------------------------
SCREENSAVER = replace(SCREENSAVER, small=screen(line=SCREENSAVER.line[1]))
WALLPAPER = replace(WALLPAPER, small=screen(line="M3.8 14.5L9 9.5L14.5 14.5", dot=circ(15.5, 8.2, 1.4)))
VIRTUAL_MACHINE = replace(VIRTUAL_MACHINE, small=screen(line=rect(8, 7.5, 8, 6, 1.2)))
SCREEN_RECORDER = replace(SCREEN_RECORDER, small=screen(line=circ(12, 10.5, 2.4)))
LOCK_SCREEN = replace(LOCK_SCREEN, small=screen(line=rect(9.5, 8.5, 5, 4.5, 1)))
SYSTEM_MONITOR = replace(SYSTEM_MONITOR, small=screen(line=poly(6, 11, 9.5, 11, 12, 7.5, 14.5, 13.5, 18, 13.5)))
LOG = replace(LOG, small=drawn(fill=LOG.fill, line="M7.5 9H16.5M7.5 12.5H16.5M7.5 16H13"))
BOOT_MENU = replace(BOOT_MENU, small=drawn(fill=BOOT_MENU.fill, line=rect(6.5, 7.5, 11, 4, 1.2)))
PACKAGE = replace(PACKAGE, small=drawn(fill=PACKAGE.fill, line=(poly(4.5, 7.5, 12, 11.5, 19.5, 7.5), "M12 11.5V20.5")))
BUG = replace(BUG, small=drawn(fill=BUG.fill, line=("M12 12V20", "M7.5 13.5H4.5M16.5 13.5H19.5")))
THERMOMETER = replace(THERMOMETER, small=drawn(fill=THERMOMETER.fill, dot=circ(12, 16.6, 1.4)))
SCREEN_KEYBOARD = replace(
    SCREEN_KEYBOARD, small=drawn(fill=SCREEN_KEYBOARD.fill, line=("M3.5 11H20.5", "M8.5 15.5H15.5"))
)
# Users at 16 px keeps both people (the web family's `users`), the one behind drawn shorter.
USERS = replace(
    USERS,
    small=drawn(
        fill=(circ(9, 8.5, 3), "M3.5 19.5C3.5 15.8 6 13.5 9 13.5C12 13.5 14.5 15.8 14.5 19.5Z"),
        line=("M15 5.8A3 3 0 0 1 15 11.2", "M17.5 14C19.4 14.9 20.5 16.8 20.5 19.5"),
    ),
)
COOKIE = replace(COOKIE, small=drawn(fill=COOKIE.fill, dot=(circ(9, 10, 1.4), circ(13, 14.5, 1.4))))
SLIDERS = replace(
    SLIDERS,
    small=drawn(fill=(circ(15, 8, 2.2), circ(9, 16, 2.2)), line="M4.5 8H12.8M17.2 8H19.5M4.5 16H6.8M11.2 16H19.5"),
)
LOCALE = replace(LOCALE, small=drawn(fill=LOCALE.fill))
MAGNIFIER = replace(MAGNIFIER, small=drawn(fill=MAGNIFIER.fill, line=MAGNIFIER.line[0]))
TREE = replace(TREE, small=drawn(fill=(rect(3.5, 4, 7, 4.5, 1.2), rect(12, 14, 8.5, 5, 1.2)), line="M7 8.5V16.5H12"))
SESSION = replace(
    SESSION, small=drawn(fill=SESSION.fill, line=(poly(7.5, 8, 11, 10.3, 7.5, 12.6, closed=True), "M7.5 16.2H16.5"))
)
SERVERS = replace(SERVERS, small=drawn(fill=SERVERS.fill, dot=(circ(7.5, 7.5, 1.4), circ(7.5, 16.5, 1.4))))
ACCESSIBILITY = replace(
    ACCESSIBILITY,
    small=drawn(line=("M6.5 9.5H17.5", "M12 9.5V13.5", poly(8.8, 19.5, 12, 13.5, 15.2, 19.5)), dot=circ(12, 5.8, 1.4)),
)
