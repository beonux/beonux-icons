"""Outlines list their contours in one fixed order on every platform.

Skia returns a union's contours in a platform-dependent order, so the
committed symbolic icons differed between macOS and Linux builds.
"""

from __future__ import annotations

import re
import unittest

from beonux_icons import outline, render
from beonux_icons.glyphs import devices

PATH_D = re.compile(r' d="([^"]*)"')


class OutlineOrder(unittest.TestCase):
    def test_contours_are_sorted(self):
        svg = outline.outline(render.symbolic(devices.DRIVE_SSD, 24, "Solid State Drive"))
        for d in PATH_D.findall(svg):
            contours = [c.strip() for c in re.split(r"(?=M)", d) if c.strip()]
            self.assertEqual(contours, sorted(contours), d)


if __name__ == "__main__":
    unittest.main()
