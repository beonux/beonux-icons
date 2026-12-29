"""The world flags: every code drawn once, in the round beonux flag, on the golden ladder, inert and text-free."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from beonux_icons import flags
from beonux_icons.flags import golden, shape, theme, web
from beonux_icons.flags.names import COUNTRIES, EXTRA, NAMES

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_svgs", ROOT / "scripts" / "check_svgs.py")
check_svgs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_svgs)
NS = "{http://www.w3.org/2000/svg}"
ISO_COUNT = 249
CODE = re.compile(r"^[a-z]{2}(-[a-z]{2,3})?$")
TEXT_TAGS = {"text", "tspan", "textPath"}
EMBLEM = re.compile(r'<g class="emblem" transform="translate\(([-\d.]+) ([-\d.]+)\) scale\(([-\d.]+)\)')
TOL = 0.01
TALL_EMBLEMS = {"mn"}  # the soyombo is 0.38 as wide as tall: its drawn extent stays inside, docs/FLAGS.md, rule 3
TOO_MANY_STRIPES = {"my"}  # 14 equal stripes: D / 14 = 1.57, just under r(4); docs/FLAGS.md, rule 5


class Coverage(unittest.TestCase):
    def test_every_iso_country_has_a_flag(self):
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

    def test_every_flag_is_inert(self):
        for code, text in self.svgs.items():
            self.assertEqual(check_svgs.problems(text), [], code)

    def test_no_flag_holds_text(self):
        for code, text in self.svgs.items():
            tags = {el.tag.removeprefix(NS) for el in _parse(text).iter()}
            self.assertFalse(tags & TEXT_TAGS, code)

    def test_every_flag_has_a_circle_a_rim_and_a_title(self):
        for code, text in self.svgs.items():
            root = _parse(text)
            self.assertEqual(root.get("viewBox"), "0 0 24 24", code)
            self.assertEqual(root.find(f"{NS}title").text, flags.title(code))
            rim = root.findall(f"{NS}circle")[-1]
            self.assertIs(root[-1], rim, f"{code}: the rim is drawn last, over the field")
            self.assertEqual(rim.get("stroke"), shape.RIM, code)
            self.assertEqual(float(rim.get("stroke-width")), shape.RIM_WIDTH, code)
            self.assertEqual(float(rim.get("r")), golden.R - shape.RIM_WIDTH / 2, code)
            clip = root.find(f"{NS}defs/{NS}clipPath/{NS}circle")
            self.assertEqual((clip.get("cx"), clip.get("cy"), clip.get("r")), ("12", "12", "11"), code)

    def test_every_flag_is_clipped_to_the_circle(self):
        for code, text in self.svgs.items():
            root = _parse(text)
            field = [el for el in root if el.tag == f"{NS}g"]
            self.assertEqual(len(field), 1, code)
            self.assertEqual(field[0].get("clip-path"), f"url(#flag-{code})", code)


class Composition(unittest.TestCase):
    """The circle's golden-ratio rules (docs/FLAGS.md, "The golden-ratio rules")."""

    @classmethod
    def setUpClass(cls):
        cls.svgs = {code: flags.svg(code) for code in flags.FLAGS}

    def test_sizes_and_places_follow_the_golden_ratio(self):
        self.assertAlmostEqual(golden.size(1) / golden.size(2), golden.PHI)
        self.assertAlmostEqual(golden.R / golden.size(1), golden.PHI)
        self.assertAlmostEqual(golden.SECTION, golden.D / golden.PHI**2)
        self.assertAlmostEqual(golden.D - golden.position(1), golden.D / golden.PHI**2)

    def test_every_emblem_has_a_golden_place_and_size(self):
        placed = [(code, *found) for code, text in self.svgs.items() for found in EMBLEM.findall(text)]
        self.assertGreater(len(placed), 100)
        for code, x, y, s in placed:
            self._on_the_ladder(code, float(x), float(y), float(s) * golden.UNIT)

    def _on_the_ladder(self, code: str, x: float, y: float, radius: float) -> None:
        positions = [golden.position(i) for i in range(-3, 4)]
        sizes = [golden.size(k) for k in range(1, 5)]
        self.assertTrue(any(abs(x - p) < TOL for p in positions), (code, "x", x))
        self.assertTrue(any(abs(y - p) < TOL for p in positions), (code, "y", y))
        self.assertTrue(any(abs(radius - z) < TOL for z in sizes), (code, "size", radius))
        if code not in TALL_EMBLEMS:
            reach = ((x - golden.C) ** 2 + (y - golden.C) ** 2) ** 0.5 + radius
            self.assertLessEqual(reach, golden.R + TOL, (code, "outside the circle"))

    def test_no_emblem_inside_another(self):
        for code, text in self.svgs.items():
            root = _parse(text)
            for g in root.iter(f"{NS}g"):
                if g.get("class") == "emblem":
                    inner = [el for el in g.iter(f"{NS}g") if el is not g and el.get("class") == "emblem"]
                    self.assertEqual(inner, [], code)

    def test_no_band_thinner_than_the_floor(self):
        for code in set(flags.FLAGS) - TOO_MANY_STRIPES:
            for el in _parse(self.svgs[code]).iter(f"{NS}rect"):
                if el.get("width") and el.get("height") and el.get("fill"):
                    w, h = float(el.get("width")), float(el.get("height"))
                    if max(w, h) >= golden.D:
                        self.assertGreaterEqual(min(w, h), golden.MIN_BAND - TOL, (code, w, h))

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
    def test_flags_are_written_for_the_theme_and_the_web(self):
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
