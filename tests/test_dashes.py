"""Dashed glyphs are cut at exact arc lengths."""

from __future__ import annotations

import itertools
import math
import re
import unittest

from beonux_icons.glyphs import status_misc

POINT = re.compile(r"(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)")


class Dashes(unittest.TestCase):
    def test_dashes_are_equal_length(self):
        lengths = []
        for d in status_misc.INVISIBLE.line:
            pts = [(float(x), float(y)) for x, y in POINT.findall(d)]
            lengths.append(sum(math.dist(a, b) for a, b in itertools.pairwise(pts)))
        self.assertLess(max(lengths) - min(lengths), 0.02, lengths)


if __name__ == "__main__":
    unittest.main()
