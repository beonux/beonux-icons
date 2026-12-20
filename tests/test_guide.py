"""The guideline figures draw from the catalogue and parse as SVG."""

from __future__ import annotations

import shutil
import unittest
import xml.etree.ElementTree as ET

from tools import guide
from tools.guide_draw import RSVG


class GuideFigures(unittest.TestCase):
    def test_every_figure_is_valid_svg(self):
        for name, draw in guide.FIGURES.items():
            if name == "symbol-pixel-fitting" and not shutil.which(RSVG):
                continue  # reads pixels back through librsvg
            with self.subTest(name=name):
                root = ET.fromstring(draw())  # noqa: S314 - parses SVG this test just generated
                self.assertEqual(root.get("viewBox"), "0 0 1600 900")


if __name__ == "__main__":
    unittest.main()
