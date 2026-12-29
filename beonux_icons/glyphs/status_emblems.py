"""Emblems: small marks laid over file and folder icons.

An emblem is a filled disc with a white rim; the glyph sits inside it in
heavy white strokes. The disc is the frame, so no glyph repeats a ring,
and each is one bold idea kept inside about 5..19 so it reads at 16 px.
Closed shapes render as outlines (no glaze); a heavy stroke on a small
closed shape reads solid.
"""

from __future__ import annotations

from .base import arc, circ, drawn, poly, rect
from .status_shapes import rounded, star_points

DEFAULT = drawn(line=poly(6.5, 12.5, 10.3, 16.2, 17.5, 8.3))
IMPORTANT = drawn(line="M12 5.5V13", dot=circ(12, 17.6, 1.4))
URGENT = drawn(line=("M8.8 5.5V13", "M15.2 5.5V13"), dot=(circ(8.8, 17.6, 1.4), circ(15.2, 17.6, 1.4)))
UNREADABLE = drawn(line=("M7.5 7.5L16.5 16.5", "M16.5 7.5L7.5 16.5"))
READONLY = drawn(fill=rect(6.5, 11, 11, 8, 1.6), line="M8.8 11V8.6A3.2 3.2 0 0 1 15.2 8.6V11")
_STAR = rounded(star_points(12, 12.6, 7.2, 3.4), 0.8)
FAVORITE = drawn(fill=_STAR, dot=_STAR)  # solid: a kept favourite
NEW = drawn(
    fill="M12 4.5C12.5 8.9 15.1 11.5 19.5 12C15.1 12.5 12.5 15.1 12 19.5C11.5 15.1 8.9 12.5 4.5 12C8.9 11.5 11.5 8.9 12 4.5Z"
)
SYNCHRONIZING = drawn(
    line=(
        arc(12, 12, 6.2, 200, 330),
        poly(18.2, 6.6, 17.4, 9.3, 14.8, 8.6),
        arc(12, 12, 6.2, 20, 150),
        poly(5.8, 17.4, 6.6, 14.7, 9.2, 15.4),
    )
)
SHARED = drawn(
    fill=(circ(9, 9, 2.4), circ(15.5, 9.5, 2)),
    line=("M4.8 18.5A4.2 4.2 0 0 1 13.2 18.5", "M14.2 14.4A3.6 3.6 0 0 1 19.2 18"),
)
SYMLINK = drawn(line=("M6.5 18V14A4.5 4.5 0 0 1 11 9.5H17.5", poly(14.2, 6.2, 17.5, 9.5, 14.2, 12.8)))
SYSTEM = drawn(
    fill=circ(12, 12, 3.4),
    line=tuple(
        f"M{12 + 5.2 * c:.2f} {12 + 5.2 * s:.2f}L{12 + 7.2 * c:.2f} {12 + 7.2 * s:.2f}"
        for c, s in ((1, 0), (0.5, 0.866), (-0.5, 0.866), (-1, 0), (-0.5, -0.866), (0.5, -0.866))
    ),
)
WEB = drawn(fill=circ(12, 12, 7), line=("M12 5C9.6 7.6 9.6 16.4 12 19C14.4 16.4 14.4 7.6 12 5", "M5 12H19"))
MAIL = drawn(fill=rect(5, 7, 14, 10, 1.6), line=poly(5.6, 8, 12, 12.6, 18.4, 8))
PACKAGE = drawn(fill="M12 4.5L18.5 8V16L12 19.5L5.5 16V8Z", line=(poly(5.5, 8, 12, 11.5, 18.5, 8), "M12 11.5V19.5"))
PHOTOS = drawn(fill=rect(5, 6, 14, 12, 1.8), line=poly(5.4, 16.4, 9.6, 12, 12.8, 15, 14.6, 13.4, 18.6, 16.8))
DOCUMENTS = drawn(
    fill="M8 4.5H13L17 8.5V18A1.5 1.5 0 0 1 15.5 19.5H8A1.5 1.5 0 0 1 6.5 18V6A1.5 1.5 0 0 1 8 4.5Z",
    line=(poly(13, 4.5, 13, 8.5, 17, 8.5), "M9.5 13H14"),
)
DOWNLOADS = drawn(
    line=(
        "M12 4.5V13.5",
        poly(8.2, 10, 12, 13.8, 15.8, 10),
        "M6 15.5V17.5A1.5 1.5 0 0 0 7.5 19H16.5A1.5 1.5 0 0 0 18 17.5V15.5",
    )
)
DESKTOP = drawn(fill=rect(5, 5.5, 14, 9.5, 1.6), line=("M12 15V18.5", "M8.5 18.5H15.5"))
GENERIC = drawn(fill=circ(12, 12, 3.2))
MUSIC = drawn(fill=circ(9.6, 16.4, 1.9), line=("M11.5 16.4V5.5", "M11.5 5.5C13.6 6.2 16.5 7.6 16.5 10.6"))
VIDEOS = drawn(fill=poly(9, 6.5, 18, 12, 9, 17.5, closed=True))
