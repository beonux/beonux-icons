"""The build writes the committed themes, and the catalogue refuses a broken entry.

A few icons of each kind are built into a temporary folder and compared with
themes/ byte for byte. `make themes-check` does the same for every icon.
"""

from __future__ import annotations

import io
import os
import sys
import tempfile
import types
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from beonux_icons import brand, build, catalog
from beonux_icons.catalog import CatalogError, Registry
from beonux_icons.catalog.spec import Icon, badge, ceramic, symbol
from beonux_icons.glyphs.base import drawn
from tests.programs import run

ROOT = Path(__file__).resolve().parents[1]
THEMES = ROOT / "themes"
DOT = drawn(line="M4 4H20")
EACH = 3  # icons of each kind and context in the small build


def _few(reg: Registry) -> Registry:
    """The first icons of each kind in each context, one mirrored, with every alias."""
    small = Registry(aliases=reg.aliases)
    for ctx, icons in reg.entries.items():
        kinds: dict[tuple[str, bool, bool], int] = {}
        for name, icon in icons.items():
            key = (icon.kind, icon.rtl, build._accent(icon))
            kinds[key] = kinds.get(key, 0) + 1
            if kinds[key] <= EACH:
                small.entries.setdefault(ctx, {})[name] = icon
    return small


def _tree(root: Path) -> dict[str, str]:
    """Every file and link under `root`: its text, or where it points."""
    found = {}
    for folder, dirs, files in os.walk(root):
        for name in [*dirs, *files]:
            path = Path(folder, name)
            if path.is_symlink():
                found[path.relative_to(root).as_posix()] = f"-> {path.readlink()}"
            elif path.is_file():
                found[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    return found


class SmallBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.out = Path(folder.name)
        reg = _few(catalog.load())
        names = ("beonux", "beonux-dark", "beonux-gilt", "beonux-gilt-dark", "beonux-tinted")
        cls.counts = {v.name: build.build_variant(cls.out, reg, v) for v in build.variants() if v.name in names}

    def test_every_file_is_the_committed_one(self):
        for theme in self.counts:
            for name, text in _tree(self.out / theme).items():
                if name == "index.theme":
                    continue  # it lists the folders; a small build may lack one
                path = THEMES / theme / name
                with self.subTest(theme=theme, name=name):
                    want = f"-> {path.readlink()}" if path.is_symlink() else path.read_text(encoding="utf-8")
                    self.assertEqual(text, want)

    def test_the_counts_are_the_files_and_links_written(self):
        for theme, counts in self.counts.items():
            tree = _tree(self.out / theme)
            links = [n for n, text in tree.items() if text.startswith("-> ") and "@2x" not in n]
            files = [n for n, text in tree.items() if not text.startswith("-> ")]
            with self.subTest(theme=theme):
                self.assertEqual(counts, {"files": len(files) - 1, "links": len(links)})  # less index.theme

    def test_the_index_lists_every_folder(self):
        self.assertEqual(
            (self.out / "beonux" / "index.theme").read_text(encoding="utf-8"),
            (THEMES / "beonux" / "index.theme").read_text(encoding="utf-8"),
        )

    def test_a_second_build_removes_what_is_stale(self):
        variant = next(v for v in build.variants() if v.name == "beonux-gilt")
        stale = self.out / "beonux-gilt" / "scalable" / "places" / "gone.svg"
        stale.write_text("old", encoding="utf-8")
        build.build_variant(self.out, _few(catalog.load()), variant)
        self.assertFalse(stale.exists())

    def test_the_program_builds_only_the_themes_named(self):
        with tempfile.TemporaryDirectory() as out:
            done = run("-m", "beonux_icons.build", "--out", out, "--only", "beonux-slate,beonux-slate-dark")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(sorted(p.name for p in Path(out).iterdir()), ["beonux-slate", "beonux-slate-dark"])
            for theme in ("beonux-slate", "beonux-slate-dark"):
                self.assertEqual(_tree(Path(out, theme)), _committed(theme))
                self.assertRegex(done.stdout, rf"{theme} +124 files +168 links")


def _committed(theme: str) -> dict[str, str]:
    """The committed theme, without what the Finder leaves."""
    return {n: t for n, t in _tree(THEMES / theme).items() if not n.endswith(".DS_Store")}


class Logo(unittest.TestCase):
    def test_only_the_two_plain_themes_carry_the_logo(self):
        with tempfile.TemporaryDirectory() as out:
            self.assertEqual(list(brand.install(Path(out), "beonux-gilt", build.FULL_SIZES, ("symbolic",))), [])
            written = list(brand.install(Path(out), "beonux-dark", (("16", 16),), ("symbolic",)))
            self.assertEqual([p.name for p in written], ["start-here.svg", "distributor-logo.svg"])
            self.assertEqual(written[1].resolve(), written[0].resolve())


class Contract(unittest.TestCase):
    """Each fault an area can make in its catalogue stops the build, and is named."""

    def _load(self, entries: dict, aliases: dict | None = None, area: str = "first") -> Registry:
        """Load `entries` as the only area."""
        module = types.SimpleNamespace(ENTRIES=entries, ALIASES=aliases or {})
        with mock.patch.dict(sys.modules, {f"beonux_icons.catalog.{area}": module}):
            return catalog.load((area,))

    def test_a_broken_entry_is_refused(self):
        good = symbol(DOT, "Good")
        for entries, words in (
            ({"apps": {"odd": Icon("poster", DOT, "Odd")}}, "unknown kind 'poster'"),
            ({"apps": {"odd-symbolic": good}}, "register the base name"),
            ({"apps": {"odd-rtl": symbol(DOT, "Odd", rtl=True)}}, "register the base name"),
            ({"kitchen": {"odd": good}}, "unknown context 'kitchen'"),
            ({"apps": {"odd": good}, "places": {"odd": good}}, "odd already registered by first"),
        ):
            with self.subTest(words=words), self.assertRaisesRegex(CatalogError, words):
                self._load(entries)

    def test_a_broken_alias_is_refused(self):
        entries = {"apps": {"real": symbol(DOT, "Real")}}
        for table, words in (
            ({"apps": {"a": "b", "b": "a"}}, "alias loop through a"),
            ({"apps": {"a": "nothing"}}, "alias a -> nothing: no such icon in apps"),
            ({"places": {"a": "apps/nothing"}}, "alias a -> apps/nothing: no such icon"),
        ):
            with self.subTest(words=words), self.assertRaisesRegex(CatalogError, words):
                self._load(entries, table)

    def test_aliases_end_at_the_drawing(self):
        entries = {"apps": {"real": symbol(DOT, "Real")}}
        reg = self._load(entries, {"apps": {"a": "b", "b": "real", "real": "a"}, "places": {"c": "apps/real"}})
        self.assertEqual(reg.aliases, {"apps": {"a": "real", "b": "real"}, "places": {"c": "apps/real"}})
        self.assertEqual(reg.names(), {"real", "a", "b", "c"})

    def test_core_yields_a_name_that_an_area_owns(self):
        first, core = symbol(DOT, "First"), symbol(DOT, "Core")
        reg = Registry()
        catalog._add_entries(reg, "first", {"apps": {"odd": first}})
        catalog._add_entries(reg, "core", {"apps": {"odd": core, "new": core}})
        self.assertEqual(reg.entries, {"apps": {"odd": first, "new": core}})

    def test_an_area_not_written_yet_is_left_out(self):
        self.assertEqual(catalog.load(("no_such_area",)), Registry())

    def test_an_area_that_lacks_a_module_is_not_hidden(self):
        missing = ModuleNotFoundError("No module named 'other'", name="other")
        with mock.patch("importlib.import_module", side_effect=missing), self.assertRaises(ModuleNotFoundError):
            catalog.load(("first",))


class Variants(unittest.TestCase):
    def test_dusk_draws_a_tile_only_when_it_differs(self):
        dark = next(v for v in build.variants() if v.name == "beonux-dark")
        base = next(v for v in build.variants() if v.name == "beonux")
        for make in (ceramic, badge):
            with self.subTest(kind=make.__name__):
                blue, black = make(DOT, "blue", "Blue"), make(DOT, "neutral-dark", "Black")
                self.assertIsNone(build._full_renderer(blue, dark))
                light, dusk = (build._full_renderer(black, v)(32, False) for v in (base, dark))
                self.assertNotEqual(light, dusk)

    def test_main_builds_every_theme_by_default(self):
        built = []

        def note(_out: Path, _reg: Registry, v: build.Variant) -> dict[str, int]:
            built.append(v.name)
            return {"files": 1, "links": 2}

        with (
            mock.patch.object(sys, "argv", ["build", "--out", "nowhere"]),
            mock.patch.object(build, "build_variant", note),
            redirect_stdout(io.StringIO()) as said,
        ):
            build.main()
        self.assertEqual(sorted(built), sorted(p.parent.name for p in THEMES.glob("*/index.theme")))
        self.assertEqual(len(said.getvalue().splitlines()), len(built))


if __name__ == "__main__":
    unittest.main()
