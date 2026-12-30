"""The round flag's golden-ratio composition (docs/FLAGS.md, "The shape").

The flag is a circle of diameter ``D`` (22 units) at the centre of the
24-unit grid; its field is the circle's square, ``D`` by ``D``, in grid
units, with the centre at (``C``, ``C``). Every size and position an
emblem takes comes from one ladder, the radius divided by powers of phi:

    r(1) = R / phi    = 6.80   a principal emblem (a disc, a large star, a seal)
    r(2) = R / phi^2  = 4.20   a secondary emblem (a badge, a canton star)
    r(3) = R / phi^3  = 2.60   a small emblem (one of a few stars)
    r(4) = R / phi^4  = 1.60   a detail (one of many stars); also the thinnest band

An emblem's centre sits on the centre or on a golden position on each
axis: ``C`` plus or minus r(3) (the golden section of the diameter, 8.40
and 13.60), r(2) or r(1). ``place`` puts an emblem drawn in its own
20-unit box there, and marks it ``class="emblem"`` so the test can hold
every placed emblem to the ladder.
"""

from __future__ import annotations

import math

Parts = list[str]

PHI = (1 + math.sqrt(5)) / 2
D = 22.0
R = D / 2
C = R
UNIT = 10.0  # an emblem is drawn centred on (0, 0) within radius UNIT
MIN_BAND = R / PHI**4  # no stripe, band or cross narrower than r(4)


def size(k: int) -> float:
    """The k-th size on the ladder: R / phi^k."""
    return R / PHI**k


# Offsets from the centre, by step: 0, the golden section of the diameter, r(2), r(1).
OFFSETS = (0.0, size(3), size(2), size(1))


def position(i: int) -> float:
    """The golden position `i` steps from the centre on an axis (-3 to 3; negative towards the hoist or top)."""
    return C + math.copysign(OFFSETS[abs(i)], i)


SECTION = position(-1)  # the golden section of the diameter nearer the hoist: a Nordic cross's upright


def _number(v: float) -> str:
    text = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if text in {"-0", ""} else text


def place(parts: Parts, i: int, j: int, k: int, turn: float = 0) -> Parts:
    """An emblem drawn in its 20-unit box, centred at golden position (i, j) and scaled to radius r(k)."""
    rot = f" rotate({_number(turn)})" if turn else ""
    s = f"{size(k) / UNIT:.4g}"
    moved = f"translate({_number(position(i))} {_number(position(j))}) scale({s}){rot}"
    return [f'<g class="emblem" transform="{moved}">{"".join(parts)}</g>']
