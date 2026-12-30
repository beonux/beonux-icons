"""Rules that no committed icon needs today, but the next drawing may meet."""

from __future__ import annotations

import unittest
from unittest import mock

from beonux_icons import balance, fit, palette, render
from beonux_icons.family import web
from beonux_icons.glyphs import mimetypes
from beonux_icons.glyphs.base import drawn
from beonux_icons.glyphs.core import SYM
from beonux_icons.glyphs.status_levels import wireless_state

LINE = drawn(line="M4 12H20")


class Rules(unittest.TestCase):
    def test_a_pale_badge_is_deepened_until_a_white_glyph_reads(self):
        pale = ("#9FD0FF", "#7FBFFF", "#FFFFFF")
        self.assertLess(palette.contrast(pale[2], pale[0]), palette.BADGE_MIN_CONTRAST)
        with mock.patch.object(palette, "ceramic", return_value=pale):
            top, bottom, ink = palette.badge("pale")
        self.assertEqual(ink, "#FFFFFF")
        self.assertGreaterEqual(palette.contrast(ink, top), palette.BADGE_MIN_CONTRAST)
        self.assertLess(palette.contrast(ink, palette.darker(top, 0.02)), palette.BADGE_MIN_CONTRAST)  # no deeper
        for colour, before in ((top, pale[0]), (bottom, pale[1])):  # the same shift for both stops
            self.assertLess(palette.to_oklch(colour)[0], palette.to_oklch(before)[0])

    def test_a_folder_carries_its_glyph_only_where_it_reads(self):
        for size in (16, 24, 32, 128):
            embossed = "stroke-opacity" in render.folder(render.Emboss(LINE), "Folder", size=size)
            self.assertEqual(embossed, size >= render.EMBOSS_MIN, size)

    def test_a_small_document_has_a_keyline_and_a_heavier_stroke(self):
        for size, keyline, stroke in ((16, "4.8", "2.1"), (24, "2.8", "2.1"), (32, None, "1.9"), (128, None, "1.6")):
            art = render.document(LINE, "blue", "Text", size)
            with self.subTest(size=size):
                self.assertEqual('stroke-opacity="0.3"' in art, keyline is not None)
                if keyline:
                    self.assertIn(f'stroke-width="{keyline}"', art)
                self.assertIn(f'stroke-width="{stroke}"', art)

    def test_holding_a_drawing_with_no_mirror_axis_changes_nothing(self):
        self.assertIsNone(fit._axis(()))
        self.assertIsNone(fit._axis(("M4 4L20 12",)))
        anchors = ((4.0, 4.5), (9.0, 9.5))
        self.assertEqual(fit._held(anchors, None), anchors)

    def test_a_part_off_the_half_grid_has_no_golden_size(self):
        self.assertEqual(balance.size(LINE, (0, "w")), 32)
        with self.assertRaisesRegex(ValueError, r"measures 15\.300 units, off the half grid"):
            balance.size(drawn(line="M4 12H19.3"), (0, "w"))

    def test_only_absolute_paths_can_be_shrunk(self):
        self.assertEqual(mimetypes.scaled(LINE, 0.5).line, ("M8 12H16",))
        with self.assertRaisesRegex(ValueError, "relative or unknown command in 'M4 4l2 2'"):
            mimetypes.scaled(drawn(line="M4 4l2 2"), 0.5)

    def test_a_sprite_takes_family_drawings_only(self):
        with self.assertRaisesRegex(ValueError, "home: not a family SVG"):
            web.symbol("home", "<svg></svg>")

    def test_a_connected_network_is_the_plain_signal(self):
        self.assertEqual(wireless_state("connected"), SYM["network-wireless"])
        self.assertNotEqual(wireless_state("offline"), SYM["network-wireless"])


if __name__ == "__main__":
    unittest.main()
