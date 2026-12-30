"""Glyphs the desktop shell needs: editing, layout, moon phases and switches.

Off states are never drawn here: the catalogue crosses the drawing they
turn off with the shared slash (``status_marks.slash``), so the two forms
cannot drift apart.

Sizes follow the golden ratio. One part of a drawing is one, two or three
golden steps smaller than another, rounded to the half grid: 17 gives
10.5, 6.5 and 4, and 16 gives 10, 6 and 4.
``beonux_icons.balance`` names those parts, measures them on the finished
drawing and hands the figures to Lean.
"""

from .actions_comm import PERSON_CUT
from .actions_kit import SB, arrow, badge_minus, flip, head, shift, turn
from .base import Glyph, circ, drawn, merge, poly, rect
from .status_geom import knock
from .symbols_web import CLOUD

SG = 3.25  # arrow heads 6.5 across: the shorter golden part of a 17 unit shaft

# --- pointing and shapes ----------------------------------------------------
POINTER = drawn(fill=poly(8, 4, 18, 14, 12.5, 14.5, 8, 20, closed=True))
TOUCH = drawn(
    fill="M10 14.5V4.5A1.5 1.5 0 0 1 13 4.5V10.5L15.5 11C16.8 11.3 17.5 12.5 17.5 14L16.5 20H11L7 14.5L8.5 13Z"
)
_SQUARE = rect(10, 10, 10.5, 10.5, 1.5)
SHAPES = merge(drawn(fill=_SQUARE), knock(drawn(fill=circ(8.75, 8.75, 5.25)), (_SQUARE,), 2.5))
LINK = drawn(line=("M10.5 8H7.5A4 4 0 0 0 7.5 16H10.5", "M13.5 8H16.5A4 4 0 0 1 16.5 16H13.5", "M9.5 12H14.5"))
BLOCKED = drawn(fill=circ(12, 12, 8), line="M7 7L17 17")
ADD_CIRCLE = drawn(fill=circ(12, 12, 8), line=("M12 9V15", "M9 12H15"))
PERSON_REMOVE = shift(drawn(line=(*PERSON_CUT, *badge_minus())), 0.5, -0.5)

# --- effects ----------------------------------------------------------------
BLUR = drawn(
    dot=(
        circ(12, 12, 2),
        *(circ(x, y, 1.25) for x, y in ((12, 7), (12, 17), (7, 12), (17, 12))),
        *(
            circ(x, y, 0.75)
            for x, y in ((7, 7), (17, 7), (7, 17), (17, 17), (12, 3.5), (12, 20.5), (3.5, 12), (20.5, 12))
        ),
    )
)
DROP = drawn(fill="M12 3C9 7 6.75 10.5 6.75 14.75A5.25 5.25 0 0 0 17.25 14.75C17.25 10.5 15 7 12 3Z")
MOTION = drawn(fill=circ(15.25, 12, 5.25), line=("M3.5 9H7", "M3.5 12H6", "M3.5 15H7"))
BRUSH = drawn(fill="M10.5 13.5C7.5 13 6 15 6 17C6 18.5 5 19.5 4 20C8 20 11 18.5 10.5 13.5Z", line="M21 3L10.5 13.5")


def _spark(x: float, y: float, r: float) -> str:
    """A four pointed star of reach r, its sides drawn in towards the middle."""
    tips = ((x, y - r), (x + r, y), (x, y + r), (x - r, y))
    path = f"M{x} {y - r}"
    for i, (u, v) in enumerate(tips):
        p, q = tips[(i + 1) % 4]
        pull = f"{x + (u + p - 2 * x) / 5:.2f} {y + (v + q - 2 * y) / 5:.2f}"
        path += f"C{pull} {pull} {p} {q}"
    return path + "Z"


SPARKLE = drawn(fill=(_spark(9, 14, 5.25), _spark(17, 7, 3.25)))

# --- layout -----------------------------------------------------------------
_EDGE = drawn(line=("M4.5 8V6.5A2 2 0 0 1 6.5 4.5H8", "M11 4.5H13"))
BORDER = merge(_EDGE, turn(_EDGE), turn(_EDGE, 2), turn(_EDGE, 3))
PADDING = drawn(fill=(rect(4, 4, 16, 16, 2), rect(9, 9, 6, 6, 1)))
WIDTH = drawn(line=("M3.5 12H20.5", head(3.5, 12, 180, SG), head(20.5, 12, 0, SG)))
HEIGHT = turn(WIDTH)
MOVE = drawn(
    line=(
        "M12 3.5V20.5",
        "M3.5 12H20.5",
        head(12, 3.5, -90, 2),
        head(12, 20.5, 90, 2),
        head(3.5, 12, 180, 2),
        head(20.5, 12, 0, 2),
    )
)
NORTH_EAST = drawn(line=("M5.5 18.5L17.5 6.5", poly(10, 6.5, 17.5, 6.5, 17.5, 14)))
ASPECT = drawn(fill=rect(3.5, 6.75, 17, 10.5, 2), line=("M7 13V10H11", "M17 11V14H13"))
CORNER = drawn(
    line=("M4.5 19.5V14", "M4.5 14A9.5 9.5 0 0 1 14 4.5", "M14 4.5H19.5"),
    dot=tuple(circ(x, y, 1.25) for x, y in ((18.25, 18.25), (18.25, 11.5), (11.5, 18.25))),
)
ALIGN_CENTRE = drawn(
    fill=(rect(5.5, 6, 13, 4, 1), rect(8, 14, 8, 4, 1)), line=("M12 3.5V6", "M12 10V14", "M12 18V20.5")
)
ALIGN_MIDDLE = turn(ALIGN_CENTRE)
UNFOLD = drawn(line=(poly(7, 9, 12, 4, 17, 9), poly(7, 15, 12, 20, 17, 15)))
FOLD = drawn(line=(poly(7, 4, 12, 9, 17, 4), poly(7, 20, 12, 15, 17, 20)))
# --- keys and codes ---------------------------------------------------------
RETURN = drawn(line=("M19.5 7V11A2 2 0 0 1 17.5 13H4.5", head(4.5, 13, 180)))
SPACE = drawn(line="M4.5 9V14.5H19.5V9")
QR = drawn(
    fill=(rect(4, 4, 6, 6, 1), rect(14, 4, 6, 6, 1), rect(4, 14, 6, 6, 1)),
    line=("M14 16.5V14H16.5", "M20 14V16.5", "M14 20H16", "M20 20H19"),
)
PERCENT = drawn(fill=(circ(7, 7, 3), circ(17, 17, 3)), line="M18.5 5.5L5.5 18.5")
SWITCH_ON = drawn(fill=(rect(3.5, 6.75, 17, 10.5, 5.25), circ(15.25, 12, 2)))
SWITCH_OFF = flip(SWITCH_ON)

# --- transfer, places, occasions ----------------------------------------------
_DOWN = arrow(12, 11, 12, 20.5, SB)
CLOUD_DOWNLOAD = shift(merge(knock(CLOUD, _DOWN, 2.5), drawn(line=_DOWN)), -0.5, -0.5)
COMPASS = drawn(fill=(circ(12, 12, 8), poly(15, 9, 13, 13, 9, 15, 11, 11, closed=True)))
MEGAPHONE = drawn(
    fill=(poly(7.5, 9.5, 16.5, 5.5, 16.5, 18.5, 7.5, 14.5, closed=True), rect(3.5, 9.5, 4, 5, 1)),
    line=("M20.5 9.5V14.5", "M6 14.5V18.5H9.5V15.5"),
)
PARTY = drawn(
    fill=poly(7.5, 10, 14, 16.5, 3.5, 20.5, closed=True),
    line=("M12.5 9C12.5 7 14 6 13.5 3.5", "M15.5 11.5C17.5 11.5 18 10 20.5 10.5"),
    dot=(circ(17.5, 6.5, 1.25), circ(19.5, 15, 1), circ(9, 4.5, 1)),
)
CAKE = drawn(
    fill=rect(4.5, 11, 15, 9.5, 1.5),
    line=("M4.5 15C7 17 9.5 13.5 12 15C14.5 16.5 17 13.5 19.5 15", "M8 11V7.5", "M12 11V7.5", "M16 11V7.5"),
    dot=(circ(8, 4.5, 1.25), circ(12, 4.5, 1.25), circ(16, 4.5, 1.25)),
)
PAW = drawn(
    fill=(
        "M12 12C9.5 12 7 15 7 17.5C7 20.5 10 19.5 12 19.5C14 19.5 17 20.5 17 17.5C17 15 14.5 12 12 12Z",
        circ(5.75, 11, 1.75),
        circ(9.25, 6, 1.75),
        circ(14.75, 6, 1.75),
        circ(18.25, 11, 1.75),
    )
)
FLAME = drawn(
    fill="M12 3C12.5 6.5 17.25 9 17.25 14.75A5.25 5.25 0 0 1 6.75 14.75C6.75 11.5 8 10 9 8.5C9.4 10 10.2 10.7 11 10.7"
    "C11.6 8.2 11 5.5 12 3Z"
)
GEM = drawn(
    fill=poly(8, 5, 16, 5, 20, 10.5, 12, 20, 4, 10.5, closed=True), line=("M4 10.5H20", poly(9, 10.5, 12, 20, 15, 10.5))
)


# --- sun and moon -------------------------------------------------------------
def _horizon(up: bool) -> Glyph:
    """A half sun on the horizon, with the way it is going."""
    way = arrow(12, 9.5, 12, 4, SB) if up else arrow(12, 4, 12, 9.5, SB)
    return drawn(line=("M3.5 18H20.5", "M6.75 18A5.25 5.25 0 0 1 17.25 18", "M4.5 10.5L6 12", "M19.5 10.5L18 12", *way))


def _moon(lit: str) -> Glyph:
    """The moon's disc with its lit part solid."""
    return drawn(fill=circ(12, 12, 8), dot=lit)


SUNRISE, SUNSET = _horizon(True), _horizon(False)
MOON_NEW = drawn(fill=(circ(12, 12, 8), circ(9.5, 9.5, 2), circ(14.5, 14.5, 1.25)))
# The edge of the light leaves a sliver of 4, three golden steps below the disc's 16.
MOON_CRESCENT = _moon("M12 4A8 8 0 0 1 12 20A10 10 0 0 0 12 4Z")
MOON_GIBBOUS = _moon("M12 4A8 8 0 0 1 12 20A10 10 0 0 1 12 4Z")
MOON_QUARTER = _moon("M12 4A8 8 0 0 1 12 20Z")
MOON_FULL = _moon(circ(12, 12, 8))
