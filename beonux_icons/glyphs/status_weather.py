"""Weather states: the core sun (brightness Symbol), the moon and one cloud.

Overlaps give way like a mask (``knock``): the cloud is always in front.
"""

from __future__ import annotations

from .base import Glyph, circ, drawn, merge
from .core import SYM
from .status_geom import knock, xglyph
from .status_marks import BOLT, badge
from .status_shapes import MOON, cloud

SUN = SYM["brightness"]
_CLOUD = cloud()
_HIGH = cloud(0, -3.5)  # the cloud raised to leave room for what falls


def _behind(back: Glyph, front: str, pad: float = 2.3) -> Glyph:
    return merge(knock(back, (front,), pad), drawn(fill=front))


CLEAR = SUN
CLEAR_NIGHT = drawn(fill=MOON)
OVERCAST = _behind(drawn(fill=cloud(-0.5, -4.3)), cloud(0.4, 1))
FEW_CLOUDS = _behind(xglyph(SUN, 0.75, 0.6, 0.4), cloud(0.4, 1.5))
FEW_CLOUDS_NIGHT = _behind(xglyph(drawn(fill=MOON), 0.7, 1.2, 0.2), cloud(0.4, 1.5))
FOG = merge(knock(drawn(fill=_HIGH), ("M4 17.5H20",), 2.2), drawn(line=("M4 17.5H20", "M7 20.5H17")))
SHOWERS = merge(drawn(fill=_HIGH), drawn(line=("M8.5 17.5L7.5 20", "M12.5 17.5L11.5 20", "M16.5 17.5L15.5 20")))
SHOWERS_SCATTERED = merge(drawn(fill=_HIGH), drawn(line=("M9.5 17.5L8.5 20", "M15.5 17.5L14.5 20")))
SNOW = merge(drawn(fill=_HIGH), drawn(dot=(circ(8.5, 18.5, 1.1), circ(12, 20, 1.1), circ(15.5, 18.5, 1.1))))
_BOLT = xglyph(BOLT, 1.05, -6.6, -1.6)
STORM = merge(knock(drawn(fill=_HIGH), _BOLT.line, 2.2), _BOLT)
SEVERE = badge(drawn(fill=_CLOUD), "alert")
