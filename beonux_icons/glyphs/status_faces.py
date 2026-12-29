"""Faces (emotes): one ring, two dot eyes, one mouth stroke.

Minimal and friendly: features are single strokes on the status ring;
a face changes only the features its feeling needs. No emoji shading,
no fills beyond the eye dots.
"""

from __future__ import annotations

from .base import Glyph, circ, drawn, merge, rect
from .status_geom import knock, xglyph

HEAD = circ(12, 12, 8.5)
EYES = (circ(9, 10, 1.15), circ(15, 10, 1.15))
SMILE = "M8.6 13.9C10.5 16.4 13.5 16.4 15.4 13.9"
FROWN = "M8.9 16.6C10.6 14.5 13.4 14.5 15.1 16.6"
OPEN = "M8.2 13.4H15.8C15.6 15.9 14 17.6 12 17.6C10 17.6 8.4 15.9 8.2 13.4Z"
SHUT_L, SHUT_R = "M7.8 10.2H10.2", "M13.8 10.2H16.2"
HAPPY_L, HAPPY_R = "M7.8 10.6C8.3 9.3 9.7 9.3 10.2 10.6", "M13.8 10.6C14.3 9.3 15.7 9.3 16.2 10.6"


def face(*line: str, eyes: tuple[str, ...] = EYES, fill: tuple[str, ...] = ()) -> Glyph:
    """The head ring with the given features."""
    return drawn(fill=(HEAD, *fill), line=line, dot=eyes)


SMILE_FACE = face(SMILE)
SMILE_BIG = face(fill=(OPEN,))
LAUGH = face(HAPPY_L, HAPPY_R, eyes=(), fill=(OPEN,))
PLAIN = face("M9 15H15")
SAD = face(FROWN)
CRYING = face(
    "M10 16.6C11.1 15.3 12.9 15.3 14 16.6",
    fill=("M8 12.4C7.4 13.3 7.1 13.8 7.1 14.2A0.9 0.9 0 0 0 8.9 14.2C8.9 13.8 8.6 13.3 8 12.4Z",),
)
WINK = face(SMILE, SHUT_R, eyes=(EYES[0],))
KISS = face(
    "M11.3 13.3C12.9 13.3 13.1 14.9 11.9 15C13.1 15.1 12.9 16.7 11.3 16.7",
)
RASPBERRY = face("M8.6 14H15.4", "M10.4 14V15.6A1.6 1.6 0 0 0 13.6 15.6V14")
SURPRISE = face(fill=(circ(12, 15.3, 1.9),))
UNCERTAIN = face("M9 15.6L15 14.2")
WORRIED = face("M7.6 7.9L10 7", "M14 7L16.4 7.9", "M9.6 15.9C10.8 14.9 13.2 14.9 14.4 15.9")
ANGRY = face("M7.6 7L10.2 8.2", "M13.8 8.2L16.4 7", FROWN)
SMIRK = face("M9.4 15.1C11.6 15.8 14 15.3 15.4 13.5")
SICK = face("M8.4 15.4C9.6 14 10.8 14 12 15.4C13.2 16.8 14.4 16.8 15.6 15.4", SHUT_L, SHUT_R, eyes=())
TIRED = face("M10 15.6H14", SHUT_L, SHUT_R, eyes=())
YAWN = face(SHUT_L, SHUT_R, eyes=(), fill=(rect(10.4, 13.4, 3.2, 4.2, 1.6),))
EMBARRASSED = face("M10 15.4H14", "M5.9 13.6L7 12.6", "M17 13.6L18.1 12.6")
SHUT_MOUTH = face("M10 15H14", "M10 14.2V15.8", "M14 14.2V15.8")
GLASSES = merge(
    drawn(fill=(HEAD, circ(9, 10.2, 2.3), circ(15, 10.2, 2.3)), line=("M11.3 10.2H12.7", SMILE)),
)
COOL = drawn(
    fill=(HEAD, "M6.4 8.6H11V10A2.3 2.3 0 0 1 6.4 10Z", "M13 8.6H17.6V10A2.3 2.3 0 0 1 13 10Z"),
    line=("M11 8.6H13", "M9.4 15.1C11.6 15.8 14 15.3 15.4 13.5"),
)

# Angel, devil and monkey: a smaller head (r 7) leaves room for the halo, horns, ears.
_SMALL = 7 / 8.5


def _small(glyph: Glyph, dy: float) -> Glyph:
    return xglyph(glyph, _SMALL, 12 - 12 * _SMALL, 12 - 12 * _SMALL + dy)


ANGEL = merge(_small(SMILE_FACE, 2.2), drawn(fill="M7.5 4.6A4.5 1.3 0 1 0 16.5 4.6A4.5 1.3 0 1 0 7.5 4.6Z"))
DEVILISH = merge(
    _small(face("M7.6 7.2L10.2 8.4", "M13.8 8.4L16.4 7.2", "M8.8 13.6C10.6 16.2 13.4 16.2 15.2 13.6"), 1.6),
    drawn(line=("M7.2 8.2L5.4 3.8L9.4 6", "M16.8 8.2L18.6 3.8L14.6 6")),
)
_MONKEY_HEAD = _small(face(fill=("M8.6 12.6H15.4A2.6 2.6 0 0 1 15.4 17.8H8.6A2.6 2.6 0 0 1 8.6 12.6Z",)), 0.6)
MONKEY = merge(
    _MONKEY_HEAD,
    knock(drawn(fill=(circ(5.2, 11.4, 1.9), circ(18.8, 11.4, 1.9))), (_MONKEY_HEAD.fill[0],), 1.6),
)
LOVE = drawn(fill="M12 19.6C7.4 16.6 4 13.6 4 9.6A4 4 0 0 1 12 7.8A4 4 0 0 1 20 9.6C20 13.6 16.6 16.6 12 19.6Z")
