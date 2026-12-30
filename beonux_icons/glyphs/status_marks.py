"""The status badge vocabulary, shared by every status family.

One slot, bottom right (centre about 18, 18), always the same marks:

* lock: secure, encrypted
* bolt: charging
* check: done, verified, charged
* alert: the shield's own alert mark (line and dot) for errors
* ellipsis: acquiring, connecting, loading
* slash: off, disabled, muted, disconnected (crosses the whole glyph)

Ghost (dashed) strokes mean an inactive level or an absent thing.
A badge never overlaps its base: ``knock`` clears a gap, like a mask.
"""

from __future__ import annotations

from .base import Glyph, circ, drawn, merge, poly, rect
from .status_geom import knock

LOCK = drawn(fill=rect(15.5, 17.5, 5, 3.5, 1), line="M16.75 17.5V16.6A1.25 1.25 0 0 1 19.25 16.6V17.5")
BOLT = drawn(line=poly(18.9, 14.2, 16.2, 17.9, 19.8, 17.9, 17.1, 21.4))
CHECK = drawn(line=poly(15.2, 18.1, 17.3, 20.2, 20.8, 16.2))
ALERT = drawn(line="M18.5 14.5V17.6", dot=circ(18.5, 20.2, 0.95))
ELLIPSIS = drawn(dot=(circ(14.6, 19.6, 0.95), circ(17.4, 19.6, 0.95), circ(20.2, 19.6, 0.95)))
SLASH = drawn(line="M4.5 4.5L19.5 19.5")
CROSS = drawn(line=("M16 16L20.5 20.5", "M20.5 16L16 20.5"))
CLOCK = drawn(fill=circ(18, 18, 3.2), line=poly(18, 16.4, 18, 18, 19.2, 18.9))
DOT = drawn(dot=circ(18.6, 18.6, 1.4))
PLUS = drawn(line=("M18 14.8V21.2", "M14.8 18H21.2"))

BADGES = {
    "lock": LOCK,
    "bolt": BOLT,
    "check": CHECK,
    "alert": ALERT,
    "ellipsis": ELLIPSIS,
    "cross": CROSS,
    "clock": CLOCK,
    "dot": DOT,
    "plus": PLUS,
}


def _paths(mark: Glyph) -> tuple[str, ...]:
    return mark.fill + mark.line + mark.dot


def badge(base: Glyph, mark: Glyph | str, pad: float = 2.4) -> Glyph:
    """Put a badge in the bottom-right slot, clearing a gap in the base."""
    m = BADGES[mark] if isinstance(mark, str) else mark
    small = badge(base.small, m, pad) if base.small is not None else None
    out = merge(knock(base, _paths(m), pad), m)
    return Glyph(out.fill, out.line, out.dot, small)


def slash(base: Glyph, pad: float = 2.5) -> Glyph:
    """Strike the glyph through: off, disabled, muted, disconnected."""
    out = merge(knock(base, SLASH.line, pad), SLASH)
    return Glyph(out.fill, out.line, out.dot)
