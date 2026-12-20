"""Checks that hold the web glyphs and the P1 Symbols to the Design System."""

from __future__ import annotations

import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from beonux_icons import catalog, render, web_glyphs
from beonux_icons.catalog import symbols
from beonux_icons.glyphs import apps_tools, core, mimetypes
from beonux_icons.glyphs import symbols_web as W
from beonux_icons.marks import SSG
from scripts.check_svgs import problems

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"#[0-9A-Fa-f]{3,6}\b")
# The Design System's own names this batch answers (Iconography, p. 218-220 and the Symbols sheet).
DS_NAMES = ("send-to", "checkbox-checked", "document-export", "keyboard-brightness", "caps-lock", "agent")


class WebGlyphs(unittest.TestCase):
    def test_every_glyph_is_a_catalogue_drawing(self):
        reg = catalog.load()
        for name, ref in web_glyphs.GLYPHS.items():
            with self.subTest(glyph=name):
                self.assertRegex(name, r"^[a-z]+(-[a-z]+)*$")
                icon = web_glyphs.source(ref, reg)
                want = render.symbolic(icon.symbolic_glyph, web_glyphs.SIZE, web_glyphs.title(name))
                self.assertEqual(web_glyphs.svg(name, reg), want)

    def test_every_file_is_valid_inert_and_current_colour(self):
        reg = catalog.load()
        for name in web_glyphs.GLYPHS:
            svg = web_glyphs.svg(name, reg)
            with self.subTest(glyph=name):
                self.assertTrue(ET.fromstring(svg).tag.endswith("svg"))  # noqa: S314 - SVG this test made
                self.assertEqual(problems(svg), [])
                self.assertIsNone(HEX.search(svg))
                self.assertIn('stroke="currentColor"', svg)
                self.assertNotIn("<rect", svg)  # no tile: a web glyph is a plain Symbol

    def test_export_writes_every_glyph_and_the_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            count = web_glyphs.export(Path(tmp))
            index = json.loads((Path(tmp) / "index.json").read_text(encoding="utf-8"))
            self.assertEqual(count, len(web_glyphs.GLYPHS))
            self.assertEqual([e["name"] for e in index], list(web_glyphs.GLYPHS))
            self.assertEqual(sorted(p.stem for p in Path(tmp).glob("*.svg")), sorted(web_glyphs.GLYPHS))

    def test_docs_list_every_glyph(self):
        doc = (ROOT / "docs" / "WEB-GLYPHS.md").read_text(encoding="utf-8")
        for name, ref in web_glyphs.GLYPHS.items():
            with self.subTest(glyph=name):
                self.assertIn(f"| `{name}` | `{ref}` | {web_glyphs.title(name)} |", doc)


class OneDrawing(unittest.TestCase):
    """A Symbol and a theme mark with one meaning are one drawing (AGENTS.md rule 7)."""

    def test_shared_meanings_are_the_same_object(self):
        reg = catalog.load()
        pairs = {
            "cloud": (W.CLOUD, "saas"),
            "payment-card": (W.PAYMENT_CARD, "payments"),
            "chat": (W.CHAT, "consulting"),
            "chart-bar": (mimetypes.CHART, "dashboard"),
            "branch": (apps_tools.GIT, "opensource"),
            "code": (core.EDITOR, "ide"),
        }
        for name, (glyph, mark) in pairs.items():
            with self.subTest(symbol=name):
                self.assertIs(reg.entries["actions"][name].glyph, glyph)
                self.assertIs(SSG[mark].glyph, glyph)

    def test_design_system_names_resolve(self):
        names = catalog.load().names()
        self.assertEqual([n for n in DS_NAMES if n not in names], [])

    def test_every_alias_lands(self):
        reg = catalog.load()
        lost = [f"{ctx}/{a}" for ctx, t in symbols.ALIASES.items() for a in t if reg.owner.get(a) != "symbols"]
        self.assertEqual(lost, [], "an alias already answered elsewhere: drop it here")


if __name__ == "__main__":
    unittest.main()
