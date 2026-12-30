"""Knock-outs do not depend on the last digit of the platform's trigonometry.

A symmetric arc has pairs of points equally far from its chord. If the
simplifier picks between them by a plain float comparison, macOS and
Linux keep different points and build different icons.
"""

from __future__ import annotations

import itertools
import unittest
from unittest import mock

from beonux_icons.glyphs import status_geom, status_marks, status_shapes
from beonux_icons.glyphs.base import drawn

NOISE = 1e-13  # far above trig's last-digit noise, far below TIE


def _noisy(seed: int):
    """seg_dist plus a fixed, seed-dependent pattern of noise in [-NOISE, NOISE]."""
    tick = itertools.count(seed * 7919)
    real = status_geom.seg_dist
    return lambda p, a, b: real(p, a, b) + NOISE * ((next(tick) * 104729 % 201) - 100) / 100


class Ties(unittest.TestCase):
    def test_slashed_moon_is_the_same_under_noise(self):
        want = status_marks.slash(drawn(fill=status_shapes.MOON))
        for seed in range(8):
            with mock.patch.object(status_geom, "seg_dist", _noisy(seed)):
                self.assertEqual(status_marks.slash(drawn(fill=status_shapes.MOON)), want, seed)


if __name__ == "__main__":
    unittest.main()
