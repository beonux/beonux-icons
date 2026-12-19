"""The glyph reads on every Ceramic tile, from its top to its bottom."""

from __future__ import annotations

import unittest

from beonux_icons import palette, render


class CeramicInk(unittest.TestCase):
    def test_ink_holds_3_to_1_across_the_tile(self):
        for theme in palette.THEMES:
            for hue in palette.HUE:
                top, bottom, ink = palette.ceramic(hue, theme)
                for stop in (top, bottom):
                    ratio = palette.contrast(ink, stop)
                    with self.subTest(hue=hue, theme=theme, stop=stop):
                        self.assertGreaterEqual(ratio, render.MIN_CONTRAST, f"{ratio:.2f}")


if __name__ == "__main__":
    unittest.main()
