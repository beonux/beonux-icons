"""Icons that are one file in both themes read on every row of both."""

from __future__ import annotations

import unittest

from beonux_icons import build, catalog, palette, render

INK, EDGE = palette.EDGED
# At rest, on a card (the theme's own colour), under the pointer, selected, selected
# under the pointer. The others are read from pictures of GNOME's print window, 2026-12-28.
LIGHT_ROWS = ("#F2ECE3", "#FBF8F3", "#EAE4DB", "#C5C2D1", "#B8B6CC")
DARK_ROWS = ("#0D0D18", "#16172A", "#161621", "#1B1C42", "#1F204E")
SAVE = catalog.load().entries["actions"]["document-save"]
PRINTER = catalog.load().entries["devices"]["printer"]


def _drawn(icon, theme: str, size: int) -> str:
    variant = next(v for v in build.variants() if v.name == theme)
    return build._full_renderer(icon, variant)(size, False)


class EdgedColours(unittest.TestCase):
    def test_the_line_reads_on_light_rows_and_the_edge_on_dark_ones(self):
        for colour, rows in ((INK, LIGHT_ROWS), (EDGE, DARK_ROWS)):
            for row in rows:
                with self.subTest(colour=colour, row=row):
                    self.assertGreaterEqual(palette.contrast(colour, row), render.MIN_CONTRAST)

    def test_the_line_reads_on_its_own_edge(self):
        self.assertGreaterEqual(palette.contrast(INK, EDGE), render.MIN_CONTRAST)

    def test_neither_colour_would_do_alone(self):
        for colour in (INK, EDGE):
            worst = min(palette.contrast(colour, row) for row in LIGHT_ROWS + DARK_ROWS)
            self.assertLess(worst, render.MIN_CONTRAST)


class EdgedDrawings(unittest.TestCase):
    def test_both_themes_ship_the_same_file(self):
        for icon, sizes in ((SAVE, (16, 24, 32, 128)), (PRINTER, (16, 24))):
            for size in sizes:
                with self.subTest(icon=icon.title, size=size):
                    svg = _drawn(icon, "beonux", size)
                    self.assertEqual(svg, _drawn(icon, "beonux-dark", size))
                    self.assertIn(EDGE, svg)
                    self.assertIn(INK, svg)
                    self.assertNotIn("currentColor", svg)

    def test_the_edge_lies_under_the_line_and_is_wider(self):
        svg = render.edged(SAVE.glyph, 16, "Save")
        self.assertLess(svg.index(f'stroke="{EDGE}"'), svg.rindex("<path"))
        self.assertIn('stroke-width="4.575"', svg)  # 1.25 px of line and 0.9 px on each side
        self.assertIn('stroke-width="1.875"', svg)

    def test_a_larger_printer_stays_an_object(self):
        self.assertIn("url(#metal)", _drawn(PRINTER, "beonux", 32))

    def test_other_symbols_keep_the_colour_of_their_theme(self):
        copy = catalog.load().entries["actions"]["edit-copy"]
        self.assertNotEqual(_drawn(copy, "beonux", 16), _drawn(copy, "beonux-dark", 16))


if __name__ == "__main__":
    unittest.main()
