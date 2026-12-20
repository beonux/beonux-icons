"""Symbols are fitted to the pixel grid at 16 and 24 px."""

from __future__ import annotations

import math
import re
import unittest
import xml.etree.ElementTree as ET
from dataclasses import replace

from picosvg.svg_types import SVGPath

from beonux_icons import catalog, fit, render
from beonux_icons.glyphs import status_misc

NS = "{http://www.w3.org/2000/svg}"
GRID = 24
TOLERANCE = 0.01  # px
VISIBLE_STEM = 1.0  # grid units: a straight run this long reads as a stem
FITTED_SIZES = (16, 24)
HELD = ("microphone", "microphone-in-use", *(f"microphone-sensitivity-{v}" for v in ("low", "medium", "high")))
POINT = re.compile(r"(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)")


def _symbols():
    reg = catalog.load()
    for ctx, icons in reg.entries.items():
        for name, icon in icons.items():
            if icon.kind == "symbol" or icon.symbolic:
                yield f"{ctx}/{name}", icon.symbolic_glyph


def _stroked(svg: str) -> list[str]:
    """Path data drawn with the root stroke (not the solid dots group)."""
    root = ET.fromstring(svg)  # noqa: S314 - parses SVG this test just generated
    dots = {id(p) for g in root.iter(f"{NS}g") if g.get("stroke") == "none" for p in g.iter(f"{NS}path")}
    return [p.get("d", "") for p in root.iter(f"{NS}path") if id(p) not in dots]


def _stems(d: str) -> list[float]:
    """Grid positions of straight horizontal and vertical segments (stems)."""
    out, cur, start = [], (0.0, 0.0), (0.0, 0.0)
    for cmd, args in SVGPath(d=d).absolute(inplace=False).explicit_lines(inplace=False):
        if cmd == "M":
            cur = start = args[-2:]
            continue
        end = start if cmd == "Z" else args[-2:]
        if cmd in "LZ" and math.dist(cur, end) >= VISIBLE_STEM:
            if abs(end[0] - cur[0]) < 1e-6:
                out.append(cur[0])
            elif abs(end[1] - cur[1]) < 1e-6:
                out.append(cur[1])
        cur = end
    return out


def _fitted_stems(glyph, d: str) -> list[float]:
    """The stems fitting snaps: a held glyph's axis stem stays on the axis (fit._held)."""
    return [v for v in _stems(d) if not (glyph.held and abs(v - GRID / 2) < TOLERANCE)]


class PixelFit(unittest.TestCase):
    def test_straight_strokes_sit_on_pixel_centres(self):
        for size in FITTED_SIZES:
            scale = size / GRID
            for key, glyph in _symbols():
                for d in _stroked(render.symbolic(glyph, size, key)):
                    for v in _fitted_stems(glyph, d):
                        frac = (v * scale) % 1
                        with self.subTest(icon=key, size=size, at=v):
                            self.assertLess(abs(frac - 0.5), TOLERANCE)

    def test_fitting_moves_no_point_more_than_half_a_pixel(self):
        for size in FITTED_SIZES:
            for key, glyph in _symbols():
                art = render.pick(glyph, size)
                fx, fy = fit.fields(art, size)
                for d in art.fill + art.line + art.dot:
                    for x, y in fit.points(d):
                        with self.subTest(icon=key, size=size, point=(x, y)):
                            self.assertLessEqual(abs(fx(x) - x) * size / GRID, 0.5 + TOLERANCE)
                            self.assertLessEqual(abs(fy(y) - y) * size / GRID, 0.5 + TOLERANCE)

    def test_fitting_keeps_order(self):
        art = render.pick(status_misc.WARNING, 16)
        fx, _ = fit.fields(art, 16)
        xs = [i / 10 for i in range(GRID * 10 + 1)]
        self.assertEqual([fx(x) for x in xs], sorted(fx(x) for x in xs))

    def test_held_glyphs_stay_symmetric(self):
        # the microphone at 24 px: its axis stem would skew the capsule and cradle
        status = catalog.load().entries["status"]
        for name in HELD:
            glyph = status[name].symbolic_glyph
            self.assertTrue(glyph.held, name)
            fx, _ = fit.fields(glyph, 24)
            for d in glyph.fill + glyph.line + glyph.dot:
                for x, _y in fit.points(d):
                    with self.subTest(icon=name, x=x):
                        self.assertAlmostEqual(fx(x) - GRID / 2, GRID / 2 - fx(GRID - x), places=4)
            self.assertEqual(fx(GRID / 2), GRID / 2)

    def test_unheld_axis_stem_still_snaps(self):
        mic = catalog.load().entries["status"]["microphone"].symbolic_glyph
        fx, _ = fit.fields(replace(mic, held=False), 24)
        self.assertEqual(fx(GRID / 2), 12.5)

    def test_larger_sizes_are_not_fitted(self):
        svg = render.symbolic(status_misc.WARNING, 48, "x")
        self.assertIn(status_misc.WARNING.fill[0], svg)


if __name__ == "__main__":
    unittest.main()
