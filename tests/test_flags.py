"""The world flags: every code drawn once, in the beonux flag shape, inert and text-free."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from beonux_icons import flags
from beonux_icons.flags import shape, theme, web
from beonux_icons.flags.names import COUNTRIES, EXTRA, NAMES

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_svgs", ROOT / "scripts" / "check_svgs.py")
check_svgs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_svgs)
NS = "{http://www.w3.org/2000/svg}"
ISO_COUNT = 249
CODE = re.compile(r"^[a-z]{2}(-[a-z]{2,3})?$")
TEXT_TAGS = {"text", "tspan", "textPath"}


class Coverage(unittest.TestCase):
    def test_every_iso_country(self):
        self.assertEqual(len(COUNTRIES), ISO_COUNT)
        self.assertTrue(all(re.fullmatch(r"[a-z]{2}", c) for c in COUNTRIES))

    def test_every_code_is_drawn_or_an_alias(self):
        for code in NAMES:
            with self.subTest(code=code):
                self.assertTrue((code in flags.FLAGS) != (code in flags.SAME_AS), code)
                self.assertRegex(code, CODE)

    def test_aliases_end_at_a_drawing(self):
        for alias, code in theme.aliases().items():
            self.assertIn(code, flags.FLAGS, alias)
            self.assertNotIn(alias, flags.FLAGS, alias)

    def test_extras_are_the_language_selector_set(self):
        self.assertEqual(set(EXTRA), {"eu", "un", "gb-eng", "gb-sct", "gb-wls", "es-ct", "es-pv", "es-ga"})


def _parse(text: str) -> ET.Element:
    return ET.fromstring(text)  # noqa: S314 - parses SVG this test just generated


class Drawing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.svgs = {code: flags.svg(code) for code in NAMES}

    def test_inert(self):
        for code, text in self.svgs.items():
            self.assertEqual(check_svgs.problems(text), [], code)

    def test_never_text(self):
        for code, text in self.svgs.items():
            tags = {el.tag.removeprefix(NS) for el in _parse(text).iter()}
            self.assertFalse(tags & TEXT_TAGS, code)

    def test_shape_rim_and_title(self):
        for code, text in self.svgs.items():
            root = _parse(text)
            self.assertEqual(root.get("viewBox"), "0 0 24 24", code)
            self.assertEqual(root.find(f"{NS}title").text, flags.title(code))
            rim = root.findall(f"{NS}rect")[-1]
            self.assertEqual(rim.get("stroke"), shape.RIM, code)
            self.assertEqual(float(rim.get("stroke-width")), shape.RIM_WIDTH, code)
            clip = root.find(f"{NS}defs/{NS}clipPath/{NS}rect")
            self.assertEqual((clip.get("width"), clip.get("height")), ("22", "16.5"), code)

    def test_four_by_three(self):
        self.assertAlmostEqual(shape.FW / shape.FH, 4 / 3)

    def test_ids_are_unique_per_flag(self):
        for code, text in self.svgs.items():
            for found in re.findall(r'id="([^"]+)"', text):
                self.assertTrue(found == f"flag-{code}" or found.startswith(f"{flags.drawn(code)}-"), (code, found))

    def test_one_drawing_per_meaning(self):
        bodies = {}
        for code in flags.FLAGS:
            body = re.sub(r"<title>.*?</title>|flag-[a-z-]+", "", self.svgs[code])
            self.assertNotIn(body, bodies, f"{code} draws the same as {bodies.get(body)}")
            bodies[body] = code


class Export(unittest.TestCase):
    def test_theme_and_web(self):
        with tempfile.TemporaryDirectory() as tmp:
            files, links = theme.install(Path(tmp))
            d = Path(tmp) / theme.FOLDER / theme.CONTEXT
            self.assertEqual(files, len(flags.FLAGS))
            self.assertEqual(links, len(theme.aliases()))
            self.assertTrue((d / "flag-uk.svg").is_symlink())
            self.assertEqual((d / "flag-gp.svg").resolve(), (d / "flag-fr.svg").resolve())
            count = web.export(Path(tmp) / "web")
            index = json.loads((Path(tmp) / "web" / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(count, len(NAMES))
        self.assertEqual([e["code"] for e in index], sorted(NAMES))
        self.assertEqual(next(e for e in index if e["code"] == "gp")["same_as"], "fr")


if __name__ == "__main__":
    unittest.main()
