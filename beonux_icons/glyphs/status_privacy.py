"""Privacy indicators, peripherals and system-state marks.

Privacy indicators (camera, microphone, screen, location) are always
coloured and each has its own silhouette, so they are told apart by
shape before colour. Peripheral batteries pair a small device mark with
a level bar, so one glance says which device is running low.
"""

from __future__ import annotations

from .base import Glyph, arc, circ, drawn, held, merge, poly, rect
from .core import SECURITY, SYM, UPDATES
from .status_geom import dashed
from .status_marks import badge

# --- privacy indicators ------------------------------------------------------
CAMERA_IN_USE = drawn(
    fill=(rect(3.5, 7, 11.5, 10, 2.2), poly(15, 10.6, 20.5, 7.6, 20.5, 16.4, 15, 13.4, closed=True)),
)
_MIC = SYM["microphone"]
MICROPHONE_IN_USE = held(drawn(fill=_MIC.fill, line=_MIC.line, dot=_MIC.fill))  # a solid capsule: live
_SCREEN = rect(3.5, 4.5, 17, 11.5, 2.2)
_STAND = ("M12 16V19.5", "M8.5 19.5H15.5")
SCREEN_RECORDING = drawn(fill=(_SCREEN, circ(12, 10.25, 2.9)), line=_STAND, dot=circ(12, 10.25, 1.3))
SCREEN_SHARING = drawn(fill=_SCREEN, line=(*_STAND, "M12 13V7.6", poly(9.4, 10, 12, 7.4, 14.6, 10)))
LOCATION_IN_USE = drawn(fill="M12 20.5C9 17.6 6 14 6 10A6 6 0 0 1 18 10C18 14 15 17.6 12 20.5Z", dot=circ(12, 10, 1.4))

# --- input and audio devices ------------------------------------------------
KEYBOARD_LAYOUT = drawn(
    fill=rect(3, 6.5, 18, 11, 2),
    line="M8.5 14.5H15.5",
    dot=tuple(circ(x, 10, 0.85) for x in (7, 10, 14, 17)),
)
HEADPHONES = drawn(
    fill=(rect(4, 13, 4, 6.5, 1.6), rect(16, 13, 4, 6.5, 1.6)),
    line="M5 14V12A7 7 0 0 1 19 12V14",
)

# --- peripheral batteries: device mark above, level bar below ---------------
_MARKS = {
    "headphones": drawn(
        fill=(rect(5.5, 8.5, 3, 4.5, 1), rect(15.5, 8.5, 3, 4.5, 1)),
        line="M6.5 9V8.5A5.5 5.5 0 0 1 17.5 8.5V9",
    ),
    "mouse": drawn(fill=rect(9.25, 2.75, 5.5, 10.25, 2.75), line="M12 3.5V6.5"),
    "keyboard": drawn(
        fill=rect(3.5, 5, 17, 8, 1.6), line="M8 10.5H16", dot=tuple(circ(x, 7.8, 0.7) for x in (6.5, 10, 14, 17.5))
    ),
}
PERIPHERAL_LEVELS = {"full": 100, "good": 60, "low": 25, "empty": 0}
_BAR = drawn(fill=rect(4.5, 15.5, 13.5, 5, 1.6), line="M20 17V19")


def peripheral_battery(device: str, level: str) -> Glyph:
    """A small device mark over a battery bar filled to the named level."""
    w = 10.5 * PERIPHERAL_LEVELS[level] / 100
    fill = drawn(dot=rect(6, 17, w, 2, 0.8)) if w else drawn()
    return merge(_MARKS[device], _BAR, fill)


# --- updates, restart, security, thermal -----------------------------------
UPDATE_AVAILABLE = badge(UPDATES, "dot")
_RESTART = drawn(line=(arc(12, 12, 7, -40, 250), poly(7.2, 4.3, 9.6, 5.4, 8.5, 7.8)))  # clockwise, head at the top
RESTART_REQUIRED = badge(_RESTART, "alert")
_BACK = drawn(line=("M20.5 21V20.2A2.6 2.6 0 0 0 17.9 17.6H14.8", poly(16.6, 15.8, 14.8, 17.6, 16.6, 19.4)))
UPDATE_ROLLED_BACK = badge(UPDATES, _BACK)
VERIFICATION_FAILED = drawn(fill=SECURITY.fill, line=("M9.6 9.6L14.4 14.4", "M14.4 9.6L9.6 14.4"))
# secure boot off: the shield ghosted (absent protection) around a power mark
SECURE_BOOT_OFF = drawn(line=(*dashed(SECURITY.fill[0], 7, 2.2), arc(12, 12.4, 3.4, -45, 225), "M12 7.6V11.6"))
_WALL = drawn(
    fill=rect(3.5, 5.5, 17, 13, 1.6),
    line=("M3.5 9.8H20.5", "M3.5 14.2H20.5", "M9 5.5V9.8", "M15 5.5V9.8", "M12 9.8V14.2", "M9 14.2V18.5"),
)
FIREWALL_BLOCKED = badge(_WALL, "cross")
THERMAL_WARNING = drawn(
    fill="M10 14.4V5.5A2 2 0 0 1 14 5.5V14.4A3.9 3.9 0 1 1 10 14.4Z",
    line=("M12 17.5V8.5", "M16.5 7H18.5", "M16.5 10H18.5"),
    dot=circ(12, 17.4, 1.4),
)
