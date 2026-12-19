"""Each theme's Inherits= names every parent once, nearest first."""

from __future__ import annotations

import unittest

from beonux_icons import build


class Inheritance(unittest.TestCase):
    def test_no_theme_inherits_a_parent_twice(self):
        for v in build.variants():
            parents = v.inherits.split(",")
            with self.subTest(theme=v.name):
                self.assertEqual(len(parents), len(set(parents)), v.inherits)


if __name__ == "__main__":
    unittest.main()
