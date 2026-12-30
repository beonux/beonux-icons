"""Theme names and fallbacks are the Design Guidelines' (Icon theme).

The guide names the themes beonux (Porcelain) and beonux-dark (Dusk), with
beonux-mono and beonux-tinted, in lower case, and falls back through
Papirus, Adwaita and hicolor. The dark theme inherits beonux.
"""

from __future__ import annotations

import re
import unittest

from beonux_icons import build

FALLBACK = ["Papirus", "Adwaita", "hicolor"]


class ThemeNames(unittest.TestCase):
    def test_the_guide_names_exist(self):
        names = {v.name for v in build.variants()}
        for name in ("beonux", "beonux-dark", "beonux-mono", "beonux-tinted"):
            with self.subTest(theme=name):
                self.assertIn(name, names)

    def test_names_are_lower_case_with_hyphens(self):
        for v in build.variants():
            with self.subTest(theme=v.name):
                self.assertRegex(v.name, re.compile(r"^beonux(-[a-z]+)*$"))

    def test_every_theme_ends_in_the_guide_fallback(self):
        for v in build.variants():
            with self.subTest(theme=v.name):
                self.assertEqual(v.inherits.split(",")[-3:], FALLBACK)

    def test_every_other_theme_inherits_beonux(self):
        for v in build.variants():
            if v.name != "beonux":
                with self.subTest(theme=v.name):
                    self.assertIn("beonux", v.inherits.split(","))

    def test_a_dark_twin_is_the_dusk_version(self):
        for v in build.variants():
            with self.subTest(theme=v.name):
                self.assertEqual(v.name.endswith("-dark"), v.theme == "dark")


if __name__ == "__main__":
    unittest.main()
