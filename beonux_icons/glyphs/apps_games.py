"""Game menu categories (coral).

The GNOME games themselves are third-party apps: they keep their own
artwork on the plate (docs/PLATED-APPS.md). Only the two categories are
drawn here.
"""

from .base import circ, drawn

GAMEPAD = drawn(
    fill="M8 7.5H16C18.5 7.5 20 9.2 20.5 11.8L20.8 14.3C21 16.3 19.8 17.8 18.3 17.8C17.3 17.8 16.6 17.2 16 16.3L15.2 15H8.8L8 16.3C7.4 17.2 6.7 17.8 5.7 17.8C4.2 17.8 3 16.3 3.2 14.3L3.5 11.8C4 9.2 5.5 7.5 8 7.5Z",
    line="M8 10.3V13.7M6.3 12H9.7",
    dot=(circ(15.3, 11, 1), circ(17.3, 13, 1)),
    small=drawn(
        fill="M8 7.5H16C18.5 7.5 20 9.2 20.5 11.8L20.8 14.3C21 16.3 19.8 17.8 18.3 17.8C17.3 17.8 16.6 17.2 16 16.3L15.2 15H8.8L8 16.3C7.4 17.2 6.7 17.8 5.7 17.8C4.2 17.8 3 16.3 3.2 14.3L3.5 11.8C4 9.2 5.5 7.5 8 7.5Z",
        line="M8 10.3V13.7M6.3 12H9.7",
    ),
)
JIGSAW = drawn(
    fill="M5 8H9.3A2.4 2.4 0 1 1 13.7 8H18V11.3A2.4 2.4 0 1 1 18 15.7V19.5H5Z",
)
