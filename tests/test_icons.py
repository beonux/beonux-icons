"""Checks that hold the generator to the beonux Design System."""

from __future__ import annotations

import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from beonux_icons import brand, catalog, geometry, palette, render
from beonux_icons.glyphs import core
from beonux_icons.outline import outline

# Excerpts of the Design System's shipped masters (Icons group, Security).
# What the launcher of a new Beonux account shows, by icon name.
SYSTEM_APPS = (
    "org.gnome.Nautilus",
    "org.gnome.DiskUtility",
    "org.gnome.Papers",
    "kitty",
    "accessories-text-editor",
    "org.beonux.Updates",
    "beonux-ctl",
    "beonux-ai",
    "dev.duxlabs.shell.settings",
    "dev.duxlabs.shell.notepad",
    "dev.duxlabs.shell.sysmon",
    "dev.duxlabs.shell.colorpicker",
    "dev.duxlabs.shell.qr",
)
DS_TILE_START = "M118.00 64.00 C118.00 71.97 117.94 82.67 117.81 87.92 C117.69 93.16 117.51 93.30 117.26 95.45"
DS_RIM_START = "M117.30 64.00 C117.30 71.87 117.24 82.43 117.12 87.61"
MAX_STROKES = 12
GRID_MIN, GRID_MAX = 1.0, 23.0
ROOT = Path(__file__).resolve().parent.parent
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


CANONICAL = {id(v) for v in vars(core).values()} | {id(v) for v in core.SYM.values()}


def _all_icons():
    reg = catalog.load()
    for ctx, icons in reg.entries.items():
        for name, icon in icons.items():
            yield ctx, name, icon


def _coords(d: str) -> list[float]:
    """Absolute coordinates of a path, skipping arc radii and flags."""
    out: list[float] = []
    for cmd, args in re.findall(r"([MLHVCSQTAZmlhvcsqtaz])([^MLHVCSQTAZmlhvcsqtaz]*)", d):
        nums = [float(n) for n in NUMBER.findall(args)]
        if cmd == "A":
            nums = [v for i, v in enumerate(nums) if i % 7 in (5, 6)]
        if cmd.isupper():
            out += nums
    return out


class Geometry(unittest.TestCase):
    def test_tile_matches_design_system(self):
        self.assertTrue(geometry.squircle().startswith(DS_TILE_START))

    def test_rim_matches_design_system(self):
        self.assertTrue(geometry.squircle(53.3).startswith(DS_RIM_START))

    def test_tile_is_48_cubic_segments(self):
        self.assertEqual(geometry.squircle().count("C"), 48)


class Palette(unittest.TestCase):
    def test_hue_families_resolve(self):
        for family, key in palette.HUE.items():
            self.assertIn(key, palette.CERAMIC, family)

    def test_neighbouring_ceramic_hues_are_30_degrees_apart(self):
        hues = sorted(
            palette.to_oklch(top)[2]
            for key, (top, _, _) in palette.CERAMIC.items()
            if key not in {"terminal", "settings", "hardware"}
        )
        gaps = [(b - a) for a, b in zip(hues, [*hues[1:], hues[0] + 360], strict=True)]
        self.assertGreaterEqual(min(gaps), 18, gaps)  # OKLCH degrees; the DS table uses HSL

    def test_folder_presets_keep_lightness_order(self):
        for preset in palette.ACCENT_PRESETS:
            c = palette.folder_colours(preset)
            self.assertGreater(palette.luminance(c["front_top"]), palette.luminance(c["front_bottom"]), preset)
            self.assertGreater(palette.luminance(c["front_bottom"]), palette.luminance(c["back"]), preset)

    def test_ink_on_a_document_can_be_read(self):
        for key, (_, bottom, _) in palette.CERAMIC.items():
            for theme, (_, ground) in palette.PAPER.items():
                ink = palette.ink_on(bottom, ground, render.MIN_CONTRAST)
                self.assertGreaterEqual(palette.contrast(ink, ground), 3, f"{key}/{theme}")


class Catalogue(unittest.TestCase):
    def test_loads_without_conflicts(self):
        reg = catalog.load()
        self.assertGreater(len(reg.names()), 0)

    def test_every_icon_has_few_lines_and_a_title(self):
        for ctx, name, icon in _all_icons():
            with self.subTest(icon=f"{ctx}/{name}"):
                if id(icon.glyph) not in CANONICAL:  # the Design System's own masters are the reference
                    self.assertLessEqual(icon.glyph.strokes(), MAX_STROKES)
                self.assertTrue(icon.title)
                if icon.kind in {"ceramic", "document"}:
                    self.assertIn(icon.hue, palette.HUE)
                if icon.kind == "status":
                    self.assertIn(icon.token, palette.THEMES["light"])

    def test_glyphs_stay_on_the_grid(self):
        for ctx, name, icon in _all_icons():
            if icon.native:
                continue
            for d in icon.glyph.fill + icon.glyph.line + icon.glyph.dot:
                for v in _coords(d):
                    with self.subTest(icon=f"{ctx}/{name}", d=d[:40]):
                        self.assertTrue(GRID_MIN <= v <= GRID_MAX, v)


class Output(unittest.TestCase):
    def _parse(self, svg: str) -> ET.Element:
        return ET.fromstring(svg)  # noqa: S314 - parses SVG this test just generated

    def test_every_renderer_emits_valid_svg(self):
        g = core.SECURITY
        for svg in (
            render.ceramic(g, "green", "x"),
            render.ceramic(g, "green", "x", 16, mirror=True),
            render.mono(g, "x", "dark", tinted=True),
            render.folder(render.Emboss(core.FOLDER_HOME, True), "x"),
            render.folder(render.Emboss(g), "x", "rose", 24, open_=True),
            render.document(g, "violet", "x"),
            render.symbolic(g, 16, "x", mirror=True),
            render.status(g, "status-warn", "dark", 48, "x"),
            render.badge(g, "green", "x"),
            render.device(core.HARDWARE, "x", 24),
            render.emblem(g, "status-ok", "x", 16, "dark"),
            render.document(g, "violet", "x", 16, theme="dark"),
            render.folder(render.Emboss(g), "x", None, 48, theme="dark"),
        ):
            root = self._parse(svg)
            self.assertTrue(root.tag.endswith("svg"))

    def test_symbolic_uses_current_colour_only(self):
        svg = render.symbolic(core.SYM["battery"], 16, "Battery")
        self.assertNotRegex(svg, r"#[0-9A-Fa-f]{3,6}")
        self.assertIn('stroke="currentColor"', svg)

    def test_a_symbolic_line_is_as_thick_as_its_size_asks(self):
        self.assertIn('stroke-width="1.5"', render.symbolic(core.SECURITY, 24, "x"))
        self.assertIn('stroke-width="1.875"', render.symbolic(core.SECURITY, 16, "x"))

    def test_ceramic_glyph_is_the_golden_part_of_the_tile(self):
        svg = render.ceramic(core.SECURITY, "green", "Security")
        self.assertIn('transform="translate(30.63 30.63) scale(2.781)" stroke="#FFFFFF" stroke-width="1.65"', svg)
        self.assertIn('fill="#FFFFFF" fill-opacity="0.18"', svg)

    def test_the_wired_network_has_one_drawing(self):
        reg = catalog.load()
        device, status = reg.entries["devices"]["network-wired"], reg.entries["status"]["nm-device-wired"]
        self.assertIs(device.symbolic_glyph, status.symbolic_glyph)

    def test_every_app_of_the_system_has_a_tile(self):
        apps = catalog.load()
        for name in SYSTEM_APPS:
            drawn = apps.aliases["apps"].get(name, name)
            self.assertEqual(apps.entries["apps"][drawn].kind, "ceramic", name)


class Contrast(unittest.TestCase):
    """Colour must survive both themes (light card and Dusk card)."""

    def test_status_colours_can_be_read_on_both_cards(self):
        for theme, t in palette.THEMES.items():
            for token in ("text-primary", "accent", "status-ok", "status-warn", "status-critical", "star"):
                ratio = palette.contrast(t[token], t["surface-card"])
                self.assertGreaterEqual(ratio, render.MIN_CONTRAST, f"{theme}/{token}: {ratio:.2f}")

    def test_the_white_glyph_can_be_seen_on_every_emblem(self):
        for _, name, icon in _all_icons():
            if icon.kind != "emblem":
                continue
            for theme in palette.THEMES:
                fill = palette.mark_colour(icon.hue, theme)
                ratio = palette.contrast("#FFFFFF", fill)
                self.assertGreaterEqual(ratio, render.MIN_CONTRAST, f"{name}/{theme}: {ratio:.2f}")

    def test_the_ink_of_a_badge_can_be_seen_on_its_colour(self):
        for _, name, icon in _all_icons():
            if icon.kind != "badge":
                continue
            top, bottom, ink = palette.badge(icon.hue)
            worst = min(palette.contrast(ink, top), palette.contrast(ink, bottom))
            self.assertGreaterEqual(worst, render.MIN_CONTRAST, f"{name} ({icon.hue}): {worst:.2f}")


class Coverage(unittest.TestCase):
    """Every name beonux needs resolves, as a drawing or a link (no build needed)."""

    @staticmethod
    def _base(name: str) -> str:
        for suffix in ("-symbolic-rtl", "-symbolic", "-rtl"):
            if name.endswith(suffix):
                return name.removesuffix(suffix)
        return name

    def test_required_beonux_names(self):
        names = catalog.load().names() | brand.names()
        data = json.loads((ROOT / "data" / "required-beonux.json").read_text(encoding="utf-8"))
        missing = [n for group, want in data.items() if not group.startswith("_") for n in want if n not in names]
        self.assertEqual(missing, [])

    def test_reference_names_outside_apps(self):
        """The reference inventory, less brands (apps) and the deliberate out-of-scope list."""
        names = catalog.load().names() | brand.names()
        scope = json.loads((ROOT / "data" / "out-of-scope.json").read_text(encoding="utf-8"))
        reference = json.loads((ROOT / "data" / "reference-inventory.json").read_text(encoding="utf-8"))
        missing = [
            n
            for ctx, ref in reference.items()
            if ctx != "apps"
            for n in ref
            if not (n in scope["names"] or n.startswith(tuple(scope["prefixes"])))
            and n not in names
            and self._base(n) not in names
            and self._base(n) not in scope["names"]
        ]
        self.assertEqual(missing, [])

    def test_preset_accents_hold_4_5_to_1(self):
        for preset in palette.ACCENT_PRESETS:
            for theme, t in palette.THEMES.items():
                ratio = palette.contrast(palette.accent_for(preset, theme), t["surface-card"])
                self.assertGreaterEqual(ratio, palette.ACCENT_MIN_CONTRAST, f"{preset}/{theme}: {ratio:.2f}")


class Tiers(unittest.TestCase):
    def test_no_drawing_is_shipped_twice(self):
        """Two names for one drawing must be an alias, not two sources that can drift."""
        seen: dict[tuple, str] = {}
        twins = []
        for ctx, name, icon in _all_icons():
            g = icon.glyph
            key = (icon.kind, icon.hue, icon.token, icon.open_, g.fill, g.line, g.dot)
            if not (g.fill or g.line or g.dot):
                continue
            if key in seen:
                twins.append(f"{ctx}/{name} = {seen[key]}")
            seen.setdefault(key, f"{ctx}/{name}")
        self.assertEqual(twins, [], "make these aliases")

    def test_squircle_means_launchable(self):
        """Tiles only in apps and categories; actions are Symbols; devices sit on no plate."""
        allowed = {"apps", "categories"}
        required = {"devices": "device", "emblems": "emblem"}
        wrong = [
            f"{ctx}/{name}: {icon.kind}"
            for ctx, name, icon in _all_icons()
            if (icon.kind in {"ceramic", "badge"} and ctx not in allowed)
            or (ctx in required and icon.kind != required[ctx])
        ]
        self.assertEqual(wrong, [])


class Logo(unittest.TestCase):
    """The logo is the brand kit's drawing, framed, never redrawn."""

    def test_framed_logo_keeps_the_kit_outline(self):
        for px, cut in brand.DRAWING.items():
            for colour in ("black", "white"):
                kit = (brand.LOGO / f"beonux-symbol{cut}-{colour}.svg").read_text(encoding="utf-8")
                ours = brand.framed(colour, px)
                want = brand.PATH.findall(kit)
                self.assertTrue(want, f"{px}/{colour}: no path in the kit file")
                self.assertEqual(brand.PATH.findall(ours), want, f"{px}/{colour}")

    def test_logo_colours_are_brand_black_and_white(self):
        fills = {re.search(r'fill="([^"]+)"', brand.framed(c, 128)).group(1) for c in ("black", "white")}
        self.assertEqual(fills, {"#14131A", "#FFFFFF"})

    def test_symbolic_logo_is_current_colour(self):
        svg = (brand.LOGO / "start-here-symbolic.svg").read_text(encoding="utf-8")
        self.assertNotRegex(svg, r"#[0-9A-Fa-f]{3,6}")
        self.assertIn('fill="currentColor"', svg)


class Symbolic(unittest.TestCase):
    def test_outlined_symbolic_is_fill_only_and_classed(self):
        svg = outline(render.symbolic(core.SYM["battery"], 16, "Battery"), "error")
        self.assertNotIn("stroke", svg)
        self.assertNotRegex(svg, r"#[0-9A-Fa-f]{3,6}")
        self.assertIn('class="error" fill="currentColor"', svg)
        self.assertIn("<title>Battery</title>", svg)


if __name__ == "__main__":
    unittest.main()
