"""Checks that hold the web icon family to docs/STYLES.md.

Every meaning in ``FAMILY`` exists in all four styles and both sizes; the
line style is its catalogue Symbol; the siblings sit on the line
drawing's silhouette; every file is valid, inert and inked as its style
says; no two meanings share a drawing.
"""

from __future__ import annotations

import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from dataclasses import replace
from pathlib import Path

from picosvg import svg_pathops as ops
from picosvg.svg_types import SVGPath

from beonux_icons import catalog, palette, render, web_glyphs
from beonux_icons.family import FAMILY, line_glyph, web
from beonux_icons.family import render as R
from scripts.check_svgs import problems

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
PATH_D = re.compile(r' d="([^"]*)"')
NAME = re.compile(r"^[a-z]+(-[a-z0-9]+)*$")
SLACK = 1.0  # grid units a sibling may reach past the line drawing's outer edge
SPECK = 0.75  # grid units: a knock-out may not leave a piece smaller than this


def _box(paths: list[str]) -> tuple[float, float, float, float]:
    boxes = [SVGPath(d=d).bounding_box() for d in paths if d]
    return (
        min(b.x for b in boxes),
        min(b.y for b in boxes),
        max(b.x + b.w for b in boxes),
        max(b.y + b.h for b in boxes),
    )


def _cmds(d: str) -> list:
    return list(SVGPath(d=d).absolute(inplace=False).arcs_to_cubics(inplace=False).as_cmd_seq())


def _outer(name: str, reg: catalog.Registry) -> tuple[float, float, float, float]:
    """The line drawing's outer edge: every path stroked at 1.5, and the dots."""
    glyph = line_glyph(FAMILY[name], reg)
    stroked = [
        SVGPath.from_commands(ops.stroke(_cmds(d), "round", "round", 1.5, 4, 0.02)).d for d in glyph.fill + glyph.line
    ]
    return _box(stroked + list(glyph.dot))


def _drawn(text: str) -> list[str]:
    return PATH_D.findall(text)


class EveryStyle(unittest.TestCase):
    """A meaning enters the family only with all four styles drawn."""

    def test_every_meaning_has_every_style(self):
        for name, m in FAMILY.items():
            with self.subTest(meaning=name):
                self.assertTrue(m.solid.parts(), "solid not drawn")
                self.assertTrue(m.duotone.tone, "duotone tone not drawn")
                self.assertTrue(m.flat.body + m.flat.soft, "flat has no top-stop part")
                self.assertTrue(m.flat.detail + m.flat.line, "flat has no deep-stop part")

    def test_export_writes_every_style_and_size_and_nothing_else(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            web.export(root)
            want = {web.path(n, s, z) for n in FAMILY for s in R.STYLES for z in R.SIZES}
            want |= {f"sprite/{s}.svg" for s in R.STYLES} | {f"sprite/{s}-16.svg" for s in R.STYLES}
            got = {p.relative_to(root).as_posix() for p in root.rglob("*.svg")}
            self.assertEqual(got, want)
            index = json.loads((root / "index.json").read_text(encoding="utf-8"))
            self.assertEqual([e["name"] for e in index["icons"]], list(FAMILY))
            for style in R.STYLES:
                sprite = (root / "sprite" / f"{style}.svg").read_text(encoding="utf-8")
                self.assertEqual(problems(sprite), [])
                self.assertEqual(sorted(re.findall(r'id="bx-([a-z0-9-]+)"', sprite)), sorted(FAMILY))

    def test_names_and_aliases_are_unique(self):
        reg = catalog.load()
        seen: dict[str, str] = {}
        for name, m in FAMILY.items():
            for alias in (name, *m.aliases):
                with self.subTest(name=alias):
                    self.assertRegex(alias, NAME)
                    self.assertNotIn(alias, seen, f"also {seen.get(alias)}")
                    seen[alias] = name
            ctx, icon = m.source.split("/", 1)
            self.assertIn(icon, reg.entries[ctx], m.source)


class LineIsTheSymbol(unittest.TestCase):
    def test_line_is_the_catalogue_symbol(self):
        reg = catalog.load()
        for name, m in FAMILY.items():
            glyph = line_glyph(m, reg)
            with self.subTest(meaning=name):
                full = render.symbolic(replace(glyph, small=None), 24, m.title)
                self.assertEqual(web.svg(m, "line", 24, reg), full)
                self.assertEqual(web.svg(m, "line", 16, reg), render.symbolic(glyph, 16, m.title))

    def test_duotone_is_the_line_plus_its_tone(self):
        reg = catalog.load()
        for name, m in FAMILY.items():
            for size in R.SIZES:
                with self.subTest(meaning=name, size=size):
                    duo = web.svg(m, "duotone", size, reg)
                    plain = re.sub(r'<g class="bx-tone"[^>]*>.*?</g>', "", duo)
                    self.assertEqual(plain, web.svg(m, "line", size, reg))
                    self.assertIn(f'opacity="{R.TONE}"', duo)


class MovedGlyphs(unittest.TestCase):
    """A web glyph moves into the family with its drawing: the line files draw the same paths."""

    def test_moved_glyphs_keep_their_paths(self):
        reg = catalog.load()
        moved = {name: web_glyphs.moved(ref) for name, ref in web_glyphs.GLYPHS.items() if web_glyphs.moved(ref)}
        self.assertIn("search", moved)
        for name, family in moved.items():
            for size in R.SIZES:
                with self.subTest(glyph=name, size=size):
                    glyph = re.sub(r"<title>.*?</title>", "", web_glyphs.svg(name, reg, size))
                    icon = re.sub(r"<title>.*?</title>", "", web.svg(FAMILY[family], "line", size, reg))
                    self.assertEqual(glyph, icon)


class Silhouette(unittest.TestCase):
    """The siblings are drawn on the line drawing's silhouette (docs/STYLES.md)."""

    def test_siblings_stay_on_the_line_silhouette(self):
        reg = catalog.load()
        for name, m in FAMILY.items():
            x0, y0, x1, y1 = _outer(name, reg)
            for style in ("solid", "duotone", "flat"):
                with self.subTest(meaning=name, style=style):
                    bx0, by0, bx1, by1 = _box(_drawn(web.svg(m, style, 24, reg)))
                    self.assertGreaterEqual(bx0, x0 - SLACK)
                    self.assertGreaterEqual(by0, y0 - SLACK)
                    self.assertLessEqual(bx1, x1 + SLACK)
                    self.assertLessEqual(by1, y1 + SLACK)

    def test_filled_styles_fill_the_silhouette(self):
        reg = catalog.load()
        for name, m in FAMILY.items():
            x0, y0, x1, y1 = _outer(name, reg)
            for style in ("solid", "flat"):
                with self.subTest(meaning=name, style=style):
                    bx0, by0, bx1, by1 = _box(_drawn(web.svg(m, style, 24, reg)))
                    self.assertLessEqual(max(bx0 - x0, by0 - y0, x1 - bx1, y1 - by1), 1.5)

    def test_knock_outs_leave_no_specks(self):
        for name, m in FAMILY.items():
            for size in R.SIZES:
                for d in R.outlines(m.solid, size, merged=True) + R.outlines(m.flat, size):
                    for contour in filter(None, re.split(r"(?=M)", d)):
                        box = SVGPath(d=contour).bounding_box()
                        with self.subTest(meaning=name, size=size):
                            self.assertGreaterEqual(max(box.w, box.h), SPECK)


class Inks(unittest.TestCase):
    def test_every_file_is_valid_inert_and_inked_by_its_style(self):
        reg = catalog.load()
        for name, m in FAMILY.items():
            for style in R.STYLES:
                for size in R.SIZES:
                    text = web.svg(m, style, size, reg)
                    with self.subTest(meaning=name, style=style, size=size):
                        self.assertTrue(ET.fromstring(text).tag.endswith("svg"))  # noqa: S314 - SVG this test made
                        self.assertEqual(problems(text), [])
                        self.assertNotIn("<rect", text)  # no tile or plate
                        self.assertNotIn("Gradient", text)
                        colours = set(HEX.findall(text))
                        want = set(R.flat_inks(m.hue)) if style == "flat" else set()
                        self.assertLessEqual(colours, want)

    def test_flat_hues_hold_one_stop_at_3_to_1_on_each_card(self):
        light, dark = palette.THEMES["light"]["surface-card"], palette.THEMES["dark"]["surface-card"]
        for hue in R.FLAT_HUES:
            top, deep = R.flat_inks(hue)
            with self.subTest(hue=hue):
                self.assertGreaterEqual(palette.contrast(top, dark), R.FLAT_CONTRAST)
                self.assertGreaterEqual(palette.contrast(deep, light), R.FLAT_CONTRAST)
        self.assertEqual([m.name for m in FAMILY.values() if m.hue not in R.FLAT_HUES], [])

    def test_no_two_meanings_share_a_drawing(self):
        reg = catalog.load()
        for style in R.STYLES:
            seen: dict[str, str] = {}
            for name, m in FAMILY.items():
                body = re.sub(r"<title>.*?</title>", "", web.svg(m, style, 24, reg))
                with self.subTest(style=style, meaning=name):
                    self.assertNotIn(body, seen, f"same as {seen.get(body)}")
                seen[body] = name


class Docs(unittest.TestCase):
    def test_styles_doc_lists_every_meaning(self):
        doc = (ROOT / "docs" / "STYLES.md").read_text(encoding="utf-8")
        for name, m in FAMILY.items():
            with self.subTest(meaning=name):
                self.assertIn(f"| `{name}` | {m.title} | `{m.source}` | {m.hue} |", doc)
        for hue in R.FLAT_HUES:
            top, deep = R.flat_inks(hue)
            with self.subTest(hue=hue):
                self.assertIn(f"| `{hue}` | `{top}` | `{deep}` |", doc)


if __name__ == "__main__":
    unittest.main()
