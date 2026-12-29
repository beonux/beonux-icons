"""Shared flags: the Union Flag and the ensigns built on it.

The Union Flag follows its construction sheet (height 30): St Andrew's
white saltire 6 wide, St Patrick's red saltire 2 wide and counterchanged
(the broad white uppermost at the hoist), St George's red cross 6 wide on
a white cross 10 wide.
"""

from __future__ import annotations

from .draw import H, Parts, W, box, canton, field, poly, saltire
from .golden import position

UK_BLUE, UK_RED, WHITE = "#012169", "#C8102E", "#FFFFFF"
RED_ENSIGN = "#C8102E"


def _patrick(t: float) -> Parts:
    """St Patrick's saltire: each arm offset clockwise of the diagonal."""
    cx, cy = W / 2, H / 2
    out: Parts = []
    for px, py in ((0, 0), (W, 0), (W, H), (0, H)):
        dx, dy = px - cx, py - cy
        length = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / length, dy / length
        ox, oy = uy * t, -ux * t
        far = (px + ux * 2, py + uy * 2)
        out += poly(UK_RED, (cx, cy), far, (far[0] + ox, far[1] + oy), (cx + ox, cy + oy))
    return out


def union() -> Parts:
    """The Union Flag on the whole field."""
    u = H / 30
    return (
        field(UK_BLUE)
        + saltire(WHITE, 6 * u)
        + _patrick(2 * u)
        + box(WHITE, W / 2 - 5 * u, 0, 10 * u, H)
        + box(WHITE, 0, H / 2 - 5 * u, W, 10 * u)
        + box(UK_RED, W / 2 - 3 * u, 0, 6 * u, H)
        + box(UK_RED, 0, H / 2 - 3 * u, W, 6 * u)
    )


def ensign(ground: str, *badge: Parts) -> Parts:
    """A blue or red ensign: the Union Flag in the canton, a badge in the fly."""
    out = field(ground) + canton(union())
    for part in badge:
        out += part
    return out


def blue_ensign(*badge: Parts) -> Parts:
    """The Blue Ensign with a badge in the fly."""
    return ensign(UK_BLUE, *badge)


def red_ensign(*badge: Parts) -> Parts:
    """The Red Ensign with a badge in the fly."""
    return ensign(RED_ENSIGN, *badge)


FLY_X, FLY_Y = position(2), position(0)  # where an ensign's badge sits: golden position (2, 0)
