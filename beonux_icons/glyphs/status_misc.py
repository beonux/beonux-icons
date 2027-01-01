"""Status glyphs: dialogs, security, presence, network, devices and states.

Every drawing is built from the shared ring, triangle and alert mark
(``status_shapes``), the core Symbols, and the badge vocabulary
(``status_marks``).
"""

from __future__ import annotations

from .base import arc, circ, drawn, merge, poly, rect
from .core import SECURITY, SYM, UPDATES
from .status_geom import dashed, knock, xform
from .status_marks import badge, slash
from .status_shapes import ALERT_DOT, ALERT_LINE, MOON, RING, STAR, STAR_IN, STAR_LEFT, TRIANGLE

# --- dialogs ----------------------------------------------------------------
INFO = drawn(fill=RING, line="M12 11V16.2", dot=circ(12, 7.9, 1.05))
ERROR = drawn(fill=RING, line=("M9.2 9.2L14.8 14.8", "M14.8 9.2L9.2 14.8"))
WARNING = drawn(fill=TRIANGLE, line=xform(ALERT_LINE, 1, 0, 1.3), dot=xform(ALERT_DOT, 1, 0, 1.1))
QUESTION = drawn(
    fill=RING,
    line="M9.6 9.7A2.45 2.45 0 1 1 13.2 11.9C12.5 12.3 12 12.8 12 13.6V13.9",
    dot=circ(12, 16.4, 1),
)
PASSWORD = merge(SYM["lock"], drawn(dot=(circ(9, 15, 1), circ(12, 15, 1), circ(15, 15, 1))))

# --- security (the core shield) ------------------------------------------
_SHIELD = SECURITY.fill[0]
SECURITY_HIGH = SECURITY
SECURITY_MEDIUM = drawn(fill=_SHIELD, dot="M12 3.5L5.5 6.2V11.6C5.5 15.7 8.3 19 12 20.5Z")
SECURITY_LOW = SYM["security-alert"]

# --- stars ----------------------------------------------------------------
# The line of every other Symbol, and a small star inside that says yes.
STARRED = drawn(fill=STAR, dot=STAR_IN)
NON_STARRED = drawn(fill=STAR)
SEMI_STARRED = drawn(fill=STAR, dot=STAR_LEFT)

# --- presence (the status ring) ------------------------------------------
AVAILABLE = drawn(fill=RING, line=poly(8.6, 12.3, 11, 14.7, 15.6, 9.6))
AWAY = drawn(fill=RING, line=poly(12, 7.8, 12, 12, 15, 13.8))
BUSY = drawn(fill=RING, line="M8.2 12H15.8")
IDLE = drawn(fill=RING, dot=xform(MOON, 0.62, 5.6, 4.2))
INVISIBLE = drawn(line=dashed(RING, 8))
OFFLINE = drawn(fill=RING, dot=circ(12, 12, 1.2))
AVATAR = drawn(
    fill=circ(12, 8.5, 3.8),
    line="M4.8 20.2C5.6 16.2 8.4 14 12 14C15.6 14 18.4 16.2 19.2 20.2",
)

# --- devices and places seen as states -------------------------------------
_SCREEN = rect(3.5, 4.5, 17, 11.5, 2.2)
_STAND = ("M12 16V19.5", "M8.5 19.5H15.5")
COMPUTER_FAIL = drawn(fill=_SCREEN, line=(*_STAND, "M12 7.4V10.6"), dot=circ(12, 13.1, 0.95))

_FRAME = rect(3.5, 5, 17, 14, 2.2)
_HILLS = poly(3.8, 17.2, 9, 11.8, 13.2, 15.6, 15.6, 13.4, 20.2, 17.6)
IMAGE = drawn(fill=_FRAME, line=_HILLS, dot=circ(15.6, 9.4, 1.35))
IMAGE_LOADING = badge(IMAGE, "ellipsis")
IMAGE_MISSING = drawn(line=(*dashed(_FRAME, 8), _HILLS), dot=circ(15.6, 9.4, 1.35))

FOLDER_OPEN = drawn(
    line=(
        "M4.5 17.5V7.5A2 2 0 0 1 6.5 5.5H9.8L11.8 7.5H16.5A2 2 0 0 1 18.5 9.5V11",
        "M4.5 18.5L7 12.6C7.3 11.9 8 11.5 8.7 11.5H19.6C20.4 11.5 20.9 12.3 20.6 13L18.1 18.6"
        "C17.8 19.2 17.2 19.5 16.6 19.5H5.4C4.8 19.5 4.4 19 4.5 18.5Z",
    )
)
FOLDER_DRAG_ACCEPT = merge(FOLDER_OPEN, drawn(line=poly(11.2, 14, 13.2, 16, 15.2, 14)))
TRASH_FULL = drawn(
    fill="M6 8.5H18L17 18.6A2 2 0 0 1 15 20.5H9A2 2 0 0 1 7 18.6Z",
    line=("M4.5 8.5H19.5", "M7.2 8.5C7.2 5.6 9.6 4.4 11.4 5.6C12.8 3.6 16.2 4.2 16.6 7.2", "M10 12V17", "M14 12V17"),
)
BOOKMARK_MISSING = badge(drawn(fill="M7.5 3.5H15.5V20.5L11.5 17L7.5 20.5Z"), "alert")

# --- locks and changes ---------------------------------------------------
LOCKED = SYM["lock"]
UNLOCKED = drawn(fill=SYM["lock"].fill, line="M8.5 10.5V7.5A3.5 3.5 0 0 1 15.3 6.4")

# --- network topology (the core wired Symbol) ----------------------------
_WIRED = SYM["network-wired"]
_HUB, _NODE_L, _NODE_R = _WIRED.fill
_LINKS = _WIRED.line[0]
_HUB_LOCK = drawn(fill=rect(9, 5.3, 6, 3.7, 1.1), line="M10.4 5.3V5A1.6 1.6 0 0 1 13.6 5V5.3")

NETWORK_OFFLINE = slash(_WIRED)
NETWORK_ERROR = badge(drawn(fill=(_HUB, _NODE_L), line=_LINKS), "alert")
WIRED_SECURE = merge(drawn(fill=(_NODE_L, _NODE_R), line=_LINKS), _HUB_LOCK)
WIRED_SECURE_OFFLINE = slash(WIRED_SECURE)
WIRED_AUTOIP = drawn(fill=(_NODE_L, _NODE_R), line=(_LINKS, *dashed(_HUB, 4, 2.4)))
ADHOC = drawn(fill=(rect(3.5, 9.5, 6, 5, 1.2), rect(14.5, 9.5, 6, 5, 1.2)), line="M9.5 12H14.5")

# transfer arrows: up = transmit, down = receive; ghosted when idle
_UP_SHAFT, _UP_HEAD = "M8.5 19.5V5", poly(5, 8.5, 8.5, 5, 12, 8.5)
_DN_SHAFT, _DN_HEAD = "M15.5 4.5V19", poly(12, 15.5, 15.5, 19, 19, 15.5)


def transfer(tx: bool, rx: bool) -> object:
    """Network activity: solid arrows are active, ghosted arrows idle."""
    up = (_UP_SHAFT,) if tx else dashed(_UP_SHAFT, 3, 2.6)
    down = (_DN_SHAFT,) if rx else dashed(_DN_SHAFT, 3, 2.6)
    return drawn(line=(*up, _UP_HEAD, *down, _DN_HEAD))


# --- power, locations, radios ---------------------------------------------
_DIAL, _NEEDLE, _HUB_C = SYM["power-mode"].line
POWER_SAVER = drawn(line=(_DIAL, "M12 14.5L7.8 9.8", _HUB_C))
POWER_BALANCED = drawn(line=(_DIAL, "M12 14.5V8.2", _HUB_C))
AIRPLANE = drawn(
    fill="M12 3.5C12.8 3.5 13.3 4.4 13.3 5.5V9.6L20 13.4V15.4L13.3 13.6V17.2L15.4 18.8V20.4L12 19.6"
    "L8.6 20.4V18.8L10.7 17.2V13.6L4 15.4V13.4L10.7 9.6V5.5C10.7 4.4 11.2 3.5 12 3.5Z"
)
PIN = drawn(fill="M12 20.5C9 17.6 6 14 6 10A6 6 0 0 1 18 10C18 14 15 17.6 12 20.5Z", line=circ(12, 10, 2.2))
NOTIFICATIONS_OFF = slash(SYM["notification"])

# --- time, tasks, mail, printers -------------------------------------------
CLOCK = drawn(fill=RING, line=poly(12, 7.6, 12, 12, 15.2, 13.8))
TASK = drawn(fill=rect(3.5, 3.5, 15.5, 15.5, 2.5), line=("M7.5 8.5H15", "M7.5 12H12.5"))
_ENV = rect(3.5, 5.5, 17, 13, 2.2)
ENVELOPE = drawn(fill=_ENV, line=poly(4.2, 7, 12, 12.8, 19.8, 7))
ENVELOPE_OPEN = drawn(
    fill="M3.5 10.5L12 4.5L20.5 10.5V18A2 2 0 0 1 18.5 20H5.5A2 2 0 0 1 3.5 18Z",
    line=poly(3.9, 10.8, 12, 15.8, 20.1, 10.8),
)
REPLY = drawn(line=("M20.5 21V20.2A2.6 2.6 0 0 0 17.9 17.6H14.8", poly(16.6, 15.8, 14.8, 17.6, 16.6, 19.4)))
SEAL = drawn(fill=circ(18, 18, 2.9), dot=circ(18, 18, 1.1))
PAPERCLIP = drawn(
    line="M15.5 8.5L9.8 14.2A1.7 1.7 0 0 0 12.2 16.6L18 10.8A3.4 3.4 0 0 0 13.2 6L7.2 12A5.1 5.1 0 0 0 14.4 19.2L19 14.6"
)
PRINTER = drawn(
    fill=rect(4.5, 9.5, 15, 7.5, 2),
    line=("M8 9.5V5H16V9.5", "M8.5 14.5H15.5"),
    dot=circ(16.4, 12, 0.85),
)
_SHEET_OUT = "M8.5 13.5H15.5V20.5H8.5Z"
PRINTER_PRINTING = merge(knock(PRINTER, (_SHEET_OUT,), 1.9), drawn(fill=_SHEET_OUT, line="M10.5 17H13.5"))

# --- sync, updates, playlists ----------------------------------------------
SYNC = drawn(
    line=(
        arc(12, 12, 7.2, 200, 330),
        poly(19.6, 6.8, 18.3, 8.4, 16.4, 7.6),
        arc(12, 12, 7.2, 20, 150),
        poly(4.4, 17.2, 5.7, 15.6, 7.6, 16.4),
    )
)
UPDATES_URGENT = badge(UPDATES, "alert")
REPEAT = drawn(
    line=(
        "M4.5 12V10.5A3 3 0 0 1 7.5 7.5H18.5",
        poly(16, 5, 18.5, 7.5, 16, 10),
        "M19.5 12V13.5A3 3 0 0 1 16.5 16.5H5.5",
        poly(8, 19, 5.5, 16.5, 8, 14),
    )
)
SHUFFLE = drawn(
    line=(
        "M4 7.5H7C9.5 7.5 10.8 9 12 12C13.2 15 14.5 16.5 17 16.5H19.5",
        "M4 16.5H7C8.4 16.5 9.3 16 10.1 15",
        "M13.9 9C14.7 8 15.6 7.5 17 7.5H19.5",
        poly(17.5, 5.5, 19.5, 7.5, 17.5, 9.5),
        poly(17.5, 14.5, 19.5, 16.5, 17.5, 18.5),
    )
)

# --- trophies: rank by pips (no colour: colour means status) --------------
_CUP = drawn(
    fill="M7.5 4.5H16.5V9.5A4.5 4.5 0 0 1 7.5 9.5Z",
    line=(
        "M7.5 6H5.8A1.8 1.8 0 0 0 5.6 9.6L7.8 10.6",
        "M16.5 6H18.2A1.8 1.8 0 0 1 18.4 9.6L16.2 10.6",
        "M12 14V17.5",
        "M8.5 19.5A2 2 0 0 1 10.5 17.5H13.5A2 2 0 0 1 15.5 19.5Z",
    ),
)


def trophy(rank: int) -> object:
    """First place carries three pips, second two, third one."""
    pips = 4 - rank
    return merge(_CUP, drawn(dot=tuple(circ(12 + (i - (pips - 1) / 2) * 2.6, 8.2, 0.95) for i in range(pips))))
