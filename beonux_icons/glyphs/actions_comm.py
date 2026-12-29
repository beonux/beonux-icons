"""Action glyphs: mail, calls, people, media transport, session and keys.

Mail actions share the one envelope (``actions_kit.ENVELOPE``), opened at
its lower-right corner for a badge. Media transport is one vocabulary of
rounded triangles and bars.
"""

from __future__ import annotations

import math

from . import core
from .actions_kit import (
    ENV_CUT,
    SB,
    arc_arrow,
    arrow,
    badge_ban,
    badge_check,
    badge_excl,
    badge_plus,
    badge_sync,
    badge_x,
    flip,
    head,
    scale,
    shift,
    spin,
)
from .base import arc, circ, drawn, poly, rect

# --- mail-* -------------------------------------------------------------------------
REPLY = drawn(line=("M5 10.5H12.5C16.4 10.5 19.5 13.6 19.5 17.5V19", head(5, 10.5, 180)))
REPLY_ALL = drawn(line=("M9.5 10.5H13.5C16.9 10.5 19.5 13.3 19.5 16.5V19", head(9.5, 10.5, 180), head(4.5, 10.5, 180)))
_EXCL_LINE, _EXCL_DOT = badge_excl()

MAIL = {
    "mail-message-new": drawn(line=(*ENV_CUT, *badge_plus())),
    "mail-send": drawn(fill="M20.5 3.5L3.5 10.5L10.5 13.5L13.5 20.5Z", line="M20.5 3.5L10.5 13.5"),
    "mail-send-receive": drawn(line=(*ENV_CUT, *badge_sync())),
    "mail-reply-sender": REPLY,
    "mail-reply-all": REPLY_ALL,
    "mail-forward": flip(REPLY),
    "mail-mark-read": drawn(
        fill="M3.5 10.5L11 4.7A1.6 1.6 0 0 1 13 4.7L20.5 10.5V18.5A2 2 0 0 1 18.5 20.5H5.5A2 2 0 0 1 3.5 18.5Z",
        line=poly(4.5, 11.5, 12, 16.5, 19.5, 11.5),
    ),
    "mail-mark-unread": drawn(
        line=(
            "M14 5.5H5.5A2 2 0 0 0 3.5 7.5V16.5A2 2 0 0 0 5.5 18.5H18.5A2 2 0 0 0 20.5 16.5V10.5",
            poly(4.5, 7, 12, 12.5, 15.5, 10),
            circ(19, 5.5, 1.5),
        ),
        dot=circ(19, 5.5, 1.4),
    ),
    "mail-mark-important": drawn(line=(*ENV_CUT, *_EXCL_LINE), dot=_EXCL_DOT),
    "mail-mark-junk": drawn(line=(*ENV_CUT, *badge_ban())),
    "mail-mark-notjunk": drawn(line=(*ENV_CUT, *badge_check())),
}

# --- calls and people -----------------------------------------------------------------
HANDSET = drawn(
    fill=(
        "M8.6 4.5H6.5A2 2 0 0 0 4.5 6.5C4.5 13.7 10.3 19.5 17.5 19.5A2 2 0 0 0 19.5 17.5V15.4"
        "L15.8 13.8L13.9 15.9C11.4 14.8 9.2 12.6 8.1 10.1L10.2 8.2Z"
    )
)
PERSON_CUT = (circ(10, 8, 3.5), "M3.5 19.5C3.5 15.9 6.4 13.5 10 13.5C10.9 13.5 11.7 13.7 12.5 14")

PEOPLE = {
    "call-start": HANDSET,
    "call-stop": shift(scale(spin(HANDSET, 135), 0.94), 0, 1.5),
    "contact-new": drawn(line=(*PERSON_CUT, *badge_plus())),
    "address-book-new": drawn(
        line=(
            "M11 20.5H7A2 2 0 0 1 5 18.5V5.5A2 2 0 0 1 7 3.5H16A2 2 0 0 1 18 5.5V11",
            circ(11.5, 8.5, 2),
            "M8.5 14A3 3 0 0 1 14 12.8",
            *badge_plus(),
        )
    ),
    "appointment-new": drawn(
        line=(
            "M11 20H6A2.5 2.5 0 0 1 3.5 17.5V8A2.5 2.5 0 0 1 6 5.5H18A2.5 2.5 0 0 1 20.5 8V11",
            "M3.5 10H20.5",
            "M8 3.5V7M16 3.5V7",
            *badge_plus(),
        )
    ),
    "bookmark-new": drawn(
        line=("M11 16.5L5.5 20.5V5.5A2 2 0 0 1 7.5 3.5H14.5A2 2 0 0 1 16.5 5.5V11", *badge_plus()),
    ),
    "mark-location": drawn(
        fill="M12 20.5C12 20.5 18.5 14.6 18.5 9.5A6.5 6.5 0 0 0 5.5 9.5C5.5 14.6 12 20.5 12 20.5Z",
        line=circ(12, 9.5, 2.25),
    ),
    "system-switch-user": drawn(
        fill=circ(9, 8.5, 3.25),
        line=(
            "M3 19.5C3 16.2 5.7 13.5 9 13.5C12.3 13.5 15 16.2 15 19.5",
            arc(15.5, 8.5, 3, 250, 470),
            "M17 13.2C19.3 13.9 21 16 21 18.5",
        ),
    ),
}

# --- media-*: one transport vocabulary ----------------------------------------------------
PLAY = poly(8, 5, 19.5, 12, 8, 19, closed=True)
SEEK_FORWARD = drawn(
    fill=(poly(3.5, 6.5, 12, 12, 3.5, 17.5, closed=True), poly(12, 6.5, 20.5, 12, 12, 17.5, closed=True))
)
SKIP_FORWARD = drawn(fill=poly(5, 6, 15, 12, 5, 18, closed=True), line="M18.5 6V18")
REPEAT = (
    "M4 13.5V10A2.5 2.5 0 0 1 6.5 7.5H19.5",
    head(19.5, 7.5, 0, SB),
    "M20 10.5V14A2.5 2.5 0 0 1 17.5 16.5H4.5",
    head(4.5, 16.5, 180, SB),
)

MEDIA = {
    "media-playback-start": drawn(fill=PLAY),
    "media-playback-pause": drawn(fill=(rect(6, 5, 4, 14, 1.2), rect(14, 5, 4, 14, 1.2))),
    "media-playback-stop": drawn(fill=rect(5.5, 5.5, 13, 13, 2)),
    "media-record": drawn(fill=circ(12, 12, 7), line=circ(12, 12, 1.5), dot=circ(12, 12, 1.4)),
    "media-seek-forward": SEEK_FORWARD,
    "media-seek-backward": flip(SEEK_FORWARD),
    "media-skip-forward": SKIP_FORWARD,
    "media-skip-backward": flip(SKIP_FORWARD),
    "media-eject": drawn(fill=poly(12, 5, 19, 13, 5, 13, closed=True), line="M5 18.5H19"),
    "media-playlist-repeat": drawn(line=REPEAT),
    "media-playlist-repeat-song": drawn(line=REPEAT, dot=circ(12, 12, 1.4)),
    "media-playlist-shuffle": drawn(
        line=(
            "M3.5 7.5H6.5C10.5 7.5 13.5 16.5 17.5 16.5H20",
            head(20, 16.5, 0, SB),
            "M3.5 16.5H6.5C10.5 16.5 13.5 7.5 17.5 7.5H20",
            head(20, 7.5, 0, SB),
        )
    ),
    "media-playlist-consecutive": drawn(line=("M4 6.5H20", "M4 11.5H20", *arrow(4, 17, 20, 17, SB))),
    # a widescreen picture with two centred caption bars along its lower edge
    "media-view-subtitles": drawn(fill=rect(3, 5, 18, 14, 2.5), line=("M7 13.5H17", "M9.5 16.5H14.5")),
}

# --- session (also large Ceramic art) ------------------------------------------------------
SHUTDOWN = drawn(line=(arc(12, 12.5, 7.5, 300, 600), "M12 3.5V11.5"))
REBOOT = drawn(line=(*arc_arrow((12, 12.5, 7.5), 300, 600), "M12 3.5V11.5"))
MOON = "M19.5 14.5A8 8 0 1 1 9.5 4.5A6.5 6.5 0 0 0 19.5 14.5Z"


def _snowflake():
    arms, ticks = [], []
    for k in range(3):
        a = math.radians(90 + 60 * k)
        dx, dy = 8 * math.cos(a), 8 * math.sin(a)
        arms.append(poly(12 - dx, 12 - dy, 12 + dx, 12 + dy))
        for sgn in (1, -1):
            tx, ty = 12 + sgn * dx * 0.5, 12 + sgn * dy * 0.5
            ticks.append(head(tx, ty, math.degrees(a) + (180 if sgn > 0 else 0), 2.25))
    return drawn(line=(*arms, *ticks), small=drawn(line=tuple(arms)))


SESSION = {
    "system-shutdown": SHUTDOWN,
    "system-reboot": REBOOT,
    "system-log-out": drawn(
        line=(
            "M13.5 8V6A1.5 1.5 0 0 0 12 4.5H6A1.5 1.5 0 0 0 4.5 6V18A1.5 1.5 0 0 0 6 19.5H12A1.5 1.5 0 0 0 13.5 18V16",
            *arrow(9, 12, 20, 12),
        )
    ),
    # quit: the app tile, opened at its corner for the close badge
    "application-exit": drawn(
        line=(
            "M11 19.5H7A2.5 2.5 0 0 1 4.5 17V7A2.5 2.5 0 0 1 7 4.5H17A2.5 2.5 0 0 1 19.5 7V11",
            *badge_x(),
        )
    ),
    "system-lock-screen": drawn(
        fill=rect(3.5, 4, 17, 12.5, 2.5),
        line=("M9 20H15", "M12 16.5V20", rect(9.5, 9.5, 5, 4, 1), "M10.5 9.5V8.5A1.5 1.5 0 0 1 13.5 8.5V9.5"),
        small=core.SYM["lock"],
    ),
    "system-suspend": drawn(fill=MOON),
    "system-hibernate": _snowflake(),
}

# --- other system actions -------------------------------------------------------------------
_OCT = [
    (12 + 8.2 * math.cos(math.radians(22.5 + 45 * k)), 12 + 8.2 * math.sin(math.radians(22.5 + 45 * k)))
    for k in range(8)
]
SYSTEM = {
    "process-stop": drawn(
        fill=poly(*[v for p in _OCT for v in p], closed=True),
        line="M9 9L15 15M15 9L9 15",
    ),
    "system-run": core.TERMINAL,
}

# --- keyboard lock indicators: lit bar when the lock is on ------------------------------------
CAPS = "M12 4L19 11.5H15.5V15H8.5V11.5H5Z"
KEYPAD = tuple(circ(x, y, 1.2) for y in (5, 9, 13) for x in (8, 12, 16))
LIT = rect(7, 18, 10, 2.5, 1.25)

KEYS = {
    "keyboard-caps-lock": drawn(fill=CAPS, dot=LIT),
    "keyboard-caps-lock-off": drawn(fill=CAPS),
    "keyboard-num-lock": drawn(dot=(*KEYPAD, LIT)),
    "keyboard-num-lock-off": drawn(dot=KEYPAD),
    # the keyboard backlight: the keyboard with three rays above it
    "keyboard-brightness": drawn(
        fill=rect(3.5, 11, 17, 9.5, 2),
        line=("M8.5 17.5H15.5", "M12 3.5V6.5", "M6 5.1L7.6 7.6", "M18 5.1L16.4 7.6"),
        dot=tuple(circ(x, 14.25, 0.9) for x in (7.5, 10.5, 13.5, 16.5)),
    ),
}
