"""The review sheets, the guideline figures and the scenes show the drawings the build ships.

rsvg-convert and magick are stand-ins: the first copies the SVG it is given,
so a test sees what was to be drawn.
"""

from __future__ import annotations

import itertools
import re
import struct
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from unittest import mock

from beonux_icons import build, catalog
from beonux_icons.catalog.spec import symbol
from beonux_icons.family import BATCHES
from beonux_icons.glyphs.base import drawn
from beonux_icons.marks import SSG
from tests.programs import CONVERTER, MAGICK, calls, run, stand_in
from tools import context, demo, family_sheet, guide_draw, sheet, svgsheet

ROOT = Path(__file__).resolve().parents[1]
THEMES = ROOT / "themes"
# (red, green, blue, alpha) of an 8 x 10 picture; each row is written with the next PNG filter.
ROWS = [[(r, c, r ^ c, (r * r * 37 + c * 53 + r * c * 29) % 256) for c in range(8)] for r in range(10)]


def _predicted(kind: int, left: int, up: int, corner: int) -> int:
    """What the PNG filter `kind` foretells for a byte (PNG specification, section 9)."""
    guess = left + up - corner
    paeth = min((left, up, corner), key=lambda v: abs(guess - v))  # the first wins a tie
    return (0, left, up, (left + up) // 2, paeth)[kind]


def _png(rows: list) -> bytes:
    """A PNG of `rows`, row n written with filter n, its data in two chunks."""
    width, before, data = len(rows[0]), bytes(len(rows[0]) * 4), b""
    for n, row in enumerate(rows):
        now, kind = bytes(v for pixel in row for v in pixel), n % 5
        corner, left = bytes(4) + before, bytes(4) + now
        data += bytes([kind]) + bytes(
            (v - _predicted(kind, left[i], before[i], corner[i])) % 256 for i, v in enumerate(now)
        )
        before = now
    packed = zlib.compress(data)
    head = struct.pack(">IIBBBBB", width, len(rows), 8, 6, 0, 0, 0)
    chunks = ((b"IHDR", head), (b"IDAT", packed[:9]), (b"IDAT", packed[9:]), (b"IEND", b""))
    return b"\x89PNG\r\n\x1a\n" + b"".join(
        struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body)) for kind, body in chunks
    )


class Folder(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)
        self.tools = self.out / "tools"

    def program(self, *argv: object) -> str:
        """Run a tool with the stand-ins; it must end well."""
        done = run("-m", *argv, tools=self.tools)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout


class Pictures(Folder):
    def test_pixels_are_read_back_through_every_png_filter(self):
        (self.out / "a.png").write_bytes(_png(ROWS))
        tool = stand_in(self.tools, "rsvg-convert", f"cat > /dev/null\ncat '{self.out}/a.png'\n")
        with mock.patch.object(guide_draw, "RSVG", str(tool)):
            cover = guide_draw.alpha("<svg/>", 8)
        self.assertEqual(cover, [[pixel[3] / 255 for pixel in row] for row in ROWS])

    def test_the_guide_writes_each_figure_named(self):
        (self.out / "a.png").write_bytes(_png(ROWS))
        stand_in(
            self.tools, "rsvg-convert", f"case \"$*\" in *-o*) ;; *) cat '{self.out}/a.png'; exit ;; esac\n{CONVERTER}"
        )
        names = ("symbol-pixel-fitting", "color")
        said = self.program("tools.guide", self.out / "g", "--version", "9.8.7", "--only", ",".join(names))
        self.assertEqual(said.split(), [str(self.out / "g" / f"guide-{name}-9.8.7.png") for name in names])
        for name in names:
            svg = self.out / "g" / f"guide-{name}-9.8.7.svg"
            self.assertEqual(ET.parse(svg).getroot().get("viewBox"), "0 0 1600 900")  # noqa: S314 - made here
            self.assertIn(f"-z 2 {svg} -o {svg.with_suffix('.png')}", calls(self.tools))
        fitting = (self.out / "g" / "guide-symbol-pixel-fitting-9.8.7.svg").read_text(encoding="utf-8")
        seen = sum(pixel[3] > 0 for row in ROWS for pixel in row)
        self.assertEqual(fitting.count("fill-opacity=") % seen, 0)
        self.assertIn('fill-opacity="0.208"', fitting)  # 53 of 255

    def test_an_icon_follows_the_theme_it_is_drawn_in(self):
        icon = guide_draw.find("places", "folder")
        for theme in ("beonux", "beonux-dark", "beonux-gilt"):
            want = (THEMES / theme / "32" / "places" / "folder.svg").read_text(encoding="utf-8")
            self.assertEqual(guide_draw.icon_svg(icon, 32, theme), want)
        odd = symbol(drawn(line="M4 4H20"), "Odd")
        with mock.patch.dict(guide_draw.VARIANTS, {"beonux": build.Variant("beonux", "", "", kinds=())}):
            self.assertIn("currentColor", guide_draw.icon_svg(odd, 24))


class ContactSheets(Folder):
    def test_each_icon_is_drawn_at_every_size(self):
        tool = stand_in(self.tools, "rsvg-convert")
        entries = dict(sheet._entries("shell"))
        with mock.patch.object(sheet, "RSVG", str(tool)):
            tiles = sheet._tiles("pointer", entries["pointer"], 128, self.out)
        large, small, tiny, light, dark = (p.read_text(encoding="utf-8") for p in tiles)
        for text, folder in ((large, "scalable"), (small, "32"), (tiny, "16")):
            (path,) = (THEMES / "beonux" / folder).rglob("pointer.svg")
            self.assertEqual(text, path.read_text(encoding="utf-8"))
        self.assertIn('stroke="#2A2320"', light)
        self.assertIn('stroke="#F1F0F8"', dark)
        self.assertTrue(calls(self.tools)[4].startswith("-w 16 -h 16 -b #0D0D18 "))

    def test_an_icon_the_theme_does_not_draw_falls_back_to_its_symbol(self):
        icon = symbol(drawn(line="M4 4H20"), "Odd")
        with mock.patch.object(build, "_full_renderer", return_value=None):
            self.assertIn("currentColor", sheet._full(icon, 24))

    def test_the_png_sheet_has_one_row_for_each_icon(self):
        stand_in(self.tools, "rsvg-convert")
        stand_in(self.tools, "magick", MAGICK)
        out = self.out / "sheet.png"
        self.program("tools.sheet", "shell", out, "--only", "pointer,touch", "--size", "64")
        said = calls(self.tools)
        self.assertEqual(sum(line.startswith("-w 64 -h 64 ") for line in said), 2)
        self.assertEqual([line.split()[-2] for line in said if "-annotate" in line], ["pointer", "touch"])
        self.assertRegex(said[-1], rf"^montage \S+row-0\.png \S+row-1\.png -tile 1x .* {re.escape(str(out))}$")
        self.assertTrue(out.exists())

    def test_the_theme_marks_are_shown_as_symbols(self):
        entries = sheet._entries("marks")
        self.assertEqual([name for name, _ in entries], [mark.name for mark in SSG.values()])
        self.assertEqual({icon.kind for _, icon in entries}, {"symbol"})


class LiveSheets(Folder):
    def test_the_svg_sheet_shows_every_icon_and_names_a_broken_area(self):
        for theme, ink in (("light", "#2A2320"), ("dark", "#F1F0F8")):
            path = self.out / f"{theme}.svg"
            said = self.program("tools.svgsheet", path, "--theme", theme, "--areas", "shell,nowhere")
            count = sum(map(len, catalog.load(("shell",)).entries.values()))
            self.assertRegex(said, rf"^{count} icons; skipped: nowhere \(ModuleNotFoundError: ")
            root = ET.parse(path).getroot()  # noqa: S314 - made here
            ns = "{http://www.w3.org/2000/svg}"
            icons = root.findall(f"{ns}svg")
            self.assertEqual(len(icons), count)
            self.assertEqual(len({(icon.get("x"), icon.get("y")) for icon in icons}), count)
            tops = [*sorted({float(icon.get("y")) for icon in icons}), float(root.get("height"))]
            for row, below in itertools.pairwise(tops):  # no row runs into the next, or off the sheet
                self.assertGreaterEqual(below - row, 48 + svgsheet.LABEL_H)
            ids = re.findall(r'\bid="([^"]+)"', path.read_text(encoding="utf-8"))
            self.assertEqual(len(ids), len(set(ids)))
            self.assertEqual(root.find(f"{ns}text").get("fill"), ink)

    def test_the_svg_sheet_cuts_a_long_name_and_draws_a_kept_icon(self):
        self.assertIn(">preferences-desk…</text>", svgsheet._label("preferences-desktop-theme", 0, 0, "#000000"))
        self.assertIn(">short</text>", svgsheet._label("short", 0, 0, "#000000"))
        icon = catalog.load().entries["apps"]["kitty"]
        with mock.patch.object(build, "_full_renderer", return_value=None):
            text = svgsheet._full(icon, 48, "dark")
        self.assertIn('stroke="#F1F0F8"', text)
        self.assertNotIn("currentColor", text)

    def test_the_family_page_shows_a_batch_in_every_style(self):
        out = self.out / "family.html"
        self.program("tools.family_sheet", out, "--batch", "4", "5")
        text = out.read_text(encoding="utf-8")
        meanings = [*BATCHES[3], *BATCHES[4]]
        self.assertIn(f"<h1>Batches 4 and 5: {len(meanings)} meanings in four styles</h1>", text)
        for meaning in meanings:
            # Four styles on two surfaces, then the head of its own row.
            self.assertEqual(text.count(f"<small>{meaning.name}</small>"), 8, meaning.name)
            self.assertIn(f"<code>{meaning.name}</code> from <code>{meaning.source}</code>", text)
        self.assertEqual(text.count('<canvas class="px"'), len(meanings) * 8)
        for picture in re.findall(r'data-src="([^"]+)"', text):
            self.assertNotIn("currentColor", picture)  # inked before the browser draws it
        inks = re.findall(r'<svg width="\d+" height="\d+" style="color:(#[0-9A-F]{6})"', text)
        self.assertEqual(len(inks), text.count("<svg "))
        self.assertEqual(set(inks), {"#2A2320", "#F1F0F8"})

    def test_the_family_page_names_its_batches(self):
        self.assertEqual(family_sheet._label([5]), "Batch 5")
        self.assertEqual(family_sheet._label([1, 2, 3]), "Batches 1, 2 and 3")


class Scenes(Folder):
    def setUp(self):
        super().setUp()
        self.wall = self.out / "wall.PNG"
        self.wall.write_bytes(b"wall")

    def test_the_context_scenes_place_every_icon(self):
        walls = ("--wallpaper-light", self.wall, "--wallpaper-dark", self.wall)
        said = self.program("tools.context", THEMES, self.out / "c", *walls)
        paths = [self.out / "c" / f"context-{theme}.svg" for theme in ("light", "dark")]
        self.assertEqual(said.split(), [str(path) for path in paths])
        icons = len(context.SIDEBAR) + len(context.FILES) + len(context.BAR) + len(context.DOCK) + 1  # and the logo
        for path in paths:
            text = path.read_text(encoding="utf-8")
            self.assertEqual(len(ET.parse(path).getroot().findall("{*}svg")), icons)  # noqa: S314 - made here
            self.assertNotIn("currentColor", text)
            self.assertIn("data:image/png;base64,d2FsbA==", text)
            self.assertIn("beonux-icons</text>", text)

    def test_an_icon_the_theme_lacks_is_left_out(self):
        self.assertEqual(context.Icons(THEMES, "light").place(("16", "apps", "nowhere"), (0, 0), 16), "")

    def test_the_demo_writes_every_frame_and_its_time(self):
        walls = ("--wallpaper-light", self.wall, "--wallpaper-dark", self.wall)
        said = self.program("tools.demo", THEMES, self.out / "d", *walls)
        story = demo.story()
        listed = (self.out / "d" / "frames.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(listed, [f"frame-{i:03d}.svg {st.delay}" for i, st in enumerate(story)])
        self.assertEqual(said, f"{len(story)} frames, {sum(st.delay for st in story) / 100:.1f} s\n")
        self.assertEqual(sorted(p.name for p in (self.out / "d").glob("*.svg")), [x.split()[0] for x in listed])
        overview = next(i for i, st in enumerate(story) if st.overview > 0)
        text = (self.out / "d" / f"frame-{overview:03d}.svg").read_text(encoding="utf-8")
        self.assertIn('<clipPath id="ws2">', text)


if __name__ == "__main__":
    unittest.main()
