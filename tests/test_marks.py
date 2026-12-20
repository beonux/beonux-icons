"""Checks that hold the theme marks and their web subset to the Design System."""

from __future__ import annotations

import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from beonux_icons import brand, catalog, geometry, palette, web
from beonux_icons.marks import PREFIX, SSG
from scripts.check_svgs import problems
from tests.test_icons import CANONICAL, GRID_MAX, GRID_MIN, MAX_STROKES, _coords

ROOT = Path(__file__).resolve().parent.parent
# The static-site themes gallery, in its order: one mark each.
THEMES = [
    "manual",
    "cli",
    "library",
    "cryptography",
    "science",
    "opensource",
    "ide",
    "app",
    "security",
    "platform",
    "api",
    "ai",
    "docs",
    "specification",
    "generator",
    "saas",
    "fintech",
    "payments",
    "banking",
    "accounting",
    "data",
    "dashboard",
    "audio",
    "consulting",
    "investment",
    "advisor",
    "agency",
    "portfolio",
    "academic",
    "research",
    "blog",
    "font",
    "planner",
    "gym",
    "cycling",
    "product",
    "ecommerce",
]
HEX = re.compile(r"#[0-9A-Fa-f]{3,6}\b")


def _drawing(glyph) -> tuple:
    return (glyph.fill, glyph.line, glyph.dot)


class Marks(unittest.TestCase):
    def test_one_mark_per_theme(self):
        self.assertEqual(list(SSG), THEMES)

    def test_keywords_are_one_lower_case_word(self):
        for keyword, mark in SSG.items():
            self.assertRegex(keyword, r"^[a-z]+$")
            self.assertEqual(mark.keyword, keyword)
            self.assertEqual(mark.name, f"{PREFIX}{keyword}")

    def test_names_never_collide_with_the_icon_themes(self):
        taken = catalog.load().names() | brand.names()
        self.assertEqual([m.name for m in SSG.values() if m.name in taken], [])

    def test_glyph_rules(self):
        for keyword, mark in SSG.items():
            with self.subTest(mark=keyword):
                if id(mark.glyph) not in CANONICAL:
                    self.assertLessEqual(mark.glyph.strokes(), MAX_STROKES)
                self.assertIn(mark.hue, palette.HUE)
                self.assertTrue(mark.title and mark.meaning)
                for d in mark.glyph.fill + mark.glyph.line + mark.glyph.dot:
                    for v in _coords(d):
                        self.assertTrue(GRID_MIN <= v <= GRID_MAX, f"{keyword}: {v}")

    def test_every_mark_is_its_own_drawing(self):
        seen: dict[tuple, str] = {}
        for keyword, mark in SSG.items():
            for size, glyph in (("full", mark.glyph), ("small", mark.glyph.small)):
                if glyph is None:
                    continue
                key = _drawing(glyph)
                with self.subTest(mark=keyword, size=size):
                    self.assertNotIn(key, seen, f"{keyword} draws the same as {seen.get(key)}")
                seen.setdefault(key, keyword)


class Reuse(unittest.TestCase):
    """A meaning beonux already draws is pointed at, never copied (AGENTS.md rule 7)."""

    @staticmethod
    def _drawn() -> dict[tuple, str]:
        reg = catalog.load()
        return {_drawing(i.glyph): f"{ctx}/{n}" for ctx, icons in reg.entries.items() for n, i in icons.items()}

    def test_reused_glyphs_are_the_catalogue_objects(self):
        reg = catalog.load()
        for keyword, mark in SSG.items():
            if not mark.reuses:
                continue
            ctx, name = mark.reuses.split("/")
            with self.subTest(mark=keyword):
                self.assertIs(reg.entries[ctx][name].glyph, mark.glyph)

    def test_new_drawings_are_not_copies(self):
        drawn = self._drawn()
        for keyword, mark in SSG.items():
            if mark.reuses:
                continue
            with self.subTest(mark=keyword):
                self.assertNotIn(_drawing(mark.glyph), drawn)


class Web(unittest.TestCase):
    def test_each_mark_exports_its_six_files(self):
        for keyword, mark in SSG.items():
            names = set(web.files(mark))
            suffixes = ("", "-light", "-dark", "-symbolic", "-favicon", "-icon")
            self.assertEqual(names, {f"{keyword}{s}.svg" for s in suffixes})

    def test_every_file_is_valid_and_inert(self):
        for mark in SSG.values():
            for name, svg in web.files(mark).items():
                with self.subTest(file=name):
                    self.assertTrue(ET.fromstring(svg).tag.endswith("svg"))  # noqa: S314 - SVG this test made
                    self.assertEqual(problems(svg, scheme=True), [])

    def test_logos_take_the_text_colour(self):
        mark = SSG["security"]
        self.assertIsNone(HEX.search(web.symbolic(mark)))
        light, dark = palette.THEMES["light"]["text-primary"], palette.THEMES["dark"]["text-primary"]
        self.assertEqual(set(HEX.findall(web.fixed(mark, "light"))), {light})
        self.assertEqual(set(HEX.findall(web.fixed(mark, "dark"))), {dark})
        adaptive = web.adaptive(mark)
        self.assertIn("prefers-color-scheme:dark", adaptive)
        self.assertEqual(set(HEX.findall(adaptive)), {light, dark})

    def test_no_tile_anywhere(self):
        """The squircle means "this opens an app"; a website is not one."""
        squircle = geometry.squircle()[:40]
        for mark in SSG.values():
            for name, svg in web.files(mark).items():
                with self.subTest(file=name):
                    self.assertNotIn(squircle, svg)
                    self.assertNotIn("Gradient", svg)

    def test_favicon_and_icon_are_the_glyph_in_its_hue(self):
        files = web.files(SSG["security"])
        light, dark = web.hue_inks("green")
        for name, px in (("security-favicon.svg", 16), ("security-icon.svg", 128)):
            with self.subTest(file=name):
                self.assertIn(f'width="{px}" height="{px}"', files[name])
                self.assertIn("prefers-color-scheme:dark", files[name])
                self.assertEqual(set(HEX.findall(files[name])), {light, dark})

    def test_hue_inks_hold_4_5_to_1_on_both_cards(self):
        for hue in {m.hue for m in SSG.values()}:
            light, dark = web.hue_inks(hue)
            with self.subTest(hue=hue):
                self.assertGreaterEqual(palette.contrast(light, palette.THEMES["light"]["surface-card"]), 4.5)
                self.assertGreaterEqual(palette.contrast(dark, palette.THEMES["dark"]["surface-card"]), 4.5)

    def test_docs_list_every_mark_as_drawn(self):
        doc = (ROOT / "docs" / "THEME-MARKS.md").read_text(encoding="utf-8")
        for keyword, mark in SSG.items():
            with self.subTest(mark=keyword):
                self.assertIn(f"| `{keyword}` | {mark.title} | {mark.meaning} | {mark.hue} |", doc)


if __name__ == "__main__":
    unittest.main()
