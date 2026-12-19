"""Tiles keep their silhouette on the Dusk (dark) surfaces."""

from __future__ import annotations

import re
import unittest

from beonux_icons import build, catalog, palette, render
from beonux_icons.glyphs import core

CARD = palette.THEMES["dark"]["surface-card"]
SILHOUETTE = 1.5  # contrast of a tile's base against the Dusk card
RIM = re.compile(r'<linearGradient id="rim"[^>]*>(.*?)</linearGradient>')


def _rim_ends_light(svg: str) -> bool:
    stops = re.findall(r'stop-color="(#[0-9A-F]{6})"', RIM.search(svg).group(1))
    return stops[-1] == "#FFFFFF"


class DuskSilhouette(unittest.TestCase):
    def test_dark_tiles_get_a_light_rim(self):
        for hue in palette.HUE:
            _, bottom, _ = palette.ceramic(hue, "dark")
            svg = render.ceramic(core.TERMINAL, hue, "x", 128, theme="dark")
            with self.subTest(hue=hue):
                self.assertEqual(palette.contrast(bottom, CARD) < SILHOUETTE, _rim_ends_light(svg))

    def test_dusk_mono_and_tinted_tiles_get_a_light_rim(self):
        for tinted in (False, True):
            self.assertTrue(_rim_ends_light(render.mono(core.TERMINAL, "x", "dark", tinted)))
            self.assertFalse(_rim_ends_light(render.mono(core.TERMINAL, "x", "light", tinted)))

    def test_light_theme_keeps_the_design_system_rim(self):
        for hue in palette.HUE:
            self.assertFalse(_rim_ends_light(render.ceramic(core.TERMINAL, hue, "x", 128)))

    def test_dark_badges_get_a_light_rim(self):
        for hue in palette.HUE:
            _, bottom, _ = palette.badge(hue)
            svg = render.badge(core.TERMINAL, hue, "x", 128, theme="dark")
            with self.subTest(hue=hue):
                self.assertEqual(palette.contrast(bottom, CARD) < SILHOUETTE, _rim_ends_light(svg))

    def test_beonux_dark_draws_the_dark_tiles(self):
        dark = next(v for v in build.variants() if v.name == "beonux-dark")
        icon = catalog.load().entries["apps"]["kitty"]
        self.assertIsNotNone(build._full_renderer(icon, dark))
        badge = catalog.load().entries["apps"]["preferences-desktop-theme"]
        self.assertTrue(build._draws(dark, badge))
        self.assertIsNotNone(build._full_renderer(badge, dark))


if __name__ == "__main__":
    unittest.main()
