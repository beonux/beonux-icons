"""VPN: the core shield with a keyhole (a private, locked tunnel).

A shield, not a horseshoe: the old tunnel arch read as a magnet, which is
the Transmission app. The connecting animation traces the shield's
outline from its crest, clockwise, one visible step per frame; the part
still to come is a dotted ghost, so the step shows even at 16 px.
"""

from __future__ import annotations

import itertools
import math

from .base import Glyph, circ, drawn, poly
from .core import SECURITY
from .status_geom import flatten
from .status_marks import badge, slash

_SHIELD = SECURITY.fill[0]
_KEYHOLE = drawn(fill=circ(12, 10.3, 2), line="M12 12.3V15.6")
VPN = drawn(fill=_SHIELD, line=_KEYHOLE.fill + _KEYHOLE.line)
VPN_ACQUIRING = badge(VPN, "ellipsis")
VPN_ERROR = badge(VPN, "alert")
VPN_DISABLED = slash(VPN)

_OUTLINE = flatten(_SHIELD, 0.1)[0][0]
_OUTLINE = [*_OUTLINE, _OUTLINE[0]]
_CUM = [0.0, *itertools.accumulate(math.dist(a, b) for a, b in itertools.pairwise(_OUTLINE))]


def _portion(t0: float, t1: float) -> str:
    """The shield outline between fractions t0 and t1 of its length, as a polyline."""
    total = _CUM[-1]
    a, b = t0 * total, t1 * total
    pts = [p for p, s in zip(_OUTLINE, _CUM, strict=True) if a <= s <= b]
    return poly(*(c for p in pts for c in p))


def _ghost(t0: float, t1: float, spacing: float = 2.6) -> tuple[str, ...]:
    """Small dots along the outline from t0 to t1: the part not yet traced."""
    a, b = t0 * _CUM[-1], t1 * _CUM[-1]
    out, mark = [], a
    for p, s in zip(_OUTLINE, _CUM, strict=True):
        if mark <= s <= b:
            out.append(circ(p[0], p[1], 0.6))
            mark = s + spacing
    return tuple(out)


def vpn_frame(frame: int, frames: int = 14) -> Glyph:
    """VPN connecting, frame 1..frames-1: the outline lit up to frame/frames from the crest."""
    f = frame / frames
    lit = (_portion(0, f),) if f > 0.02 else ()
    rest = _ghost(f + 0.05, 0.98) if f < 0.95 else ()
    return drawn(line=(*lit, *_KEYHOLE.fill, *_KEYHOLE.line), dot=rest)
