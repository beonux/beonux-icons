"""The GTK check, with a stand-in for GTK that looks names up in the committed themes.

The stand-in finds a file by name and gives four pixels: clear, then three in
the colour GTK would use. The real GTK 3 runs in `make gtk` and in CI.
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.programs import run

THEMES = Path(__file__).resolve().parents[1] / "themes"
GI = '''"""A stand-in for PyGObject."""
import types
from pathlib import Path


def require_version(name, version):
    """GTK 3 only."""
    assert (name in ("Gtk", "Gdk")) and version == "3.0"


class RGBA:
    def parse(self, spec):
        self.pixel = bytes.fromhex(spec[1:]) + bytes([255])


class Found:
    def __init__(self, path):
        self.path = path

    # Name asked for by GTK (Gio.File).
    def get_filename(self):
        return str(self.path)

    def load_symbolic(self, fg, success, warning, error):
        text = self.path.read_text(encoding="utf-8")
        colour = error if 'class="error"' in text else fg
        body = b"\\x80\\x80\\x80\\xff" if "#" in text else colour.pixel
        data = bytes(4) + body * 3
        return types.SimpleNamespace(get_pixels=lambda: data, get_n_channels=lambda: 4), True


class IconTheme:
    @classmethod
    def new(cls):
        return cls()

    def set_search_path(self, paths):
        self.root = Path(paths[0])

    def set_custom_theme(self, name):
        self.name = name

    def lookup_icon(self, name, size, flags):
        return next((Found(p) for p in sorted((self.root / self.name).rglob(f"{name}.svg"))), None)


repository = types.ModuleType("gi.repository")
repository.Gdk = types.SimpleNamespace(RGBA=RGBA)
repository.Gtk = types.SimpleNamespace(IconTheme=IconTheme)
import sys
sys.modules["gi.repository"] = repository
'''


class GtkCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        (self.folder / "gi.py").write_text(GI, encoding="utf-8")

    def _check(self, themes: Path, theme: str):
        """Run the program as `make gtk` does."""
        path = os.pathsep.join(filter(None, (str(self.folder), os.environ.get("PYTHONPATH"))))
        with mock.patch.dict(os.environ, {"PYTHONPATH": path}):
            return run("tools/gtk_check.py", themes, theme)

    def _theme(self, **changed: str) -> Path:
        """A small theme with every name the check asks for, some of them `changed`."""
        root = self.folder / "themes"
        sys.path.insert(0, str(self.folder))
        self.addCleanup(sys.path.remove, str(self.folder))
        with mock.patch.dict(sys.modules):
            from tools import gtk_check  # noqa: PLC0415 - needs the stand-in on the path

            names = [name for name, _ in gtk_check.LOOKUPS] + list(gtk_check.PLAIN)
        texts = {**dict.fromkeys(names, "currentColor"), "dialog-error-symbolic": 'class="error"', **changed}
        for name, text in texts.items():
            path = root / "small" / f"{name}.svg"
            path.parent.mkdir(parents=True, exist_ok=True)
            if text:
                path.write_text(text, encoding="utf-8")
        return root

    def test_the_committed_theme_passes(self):
        done = self._check(THEMES, "beonux")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertNotIn("MISSING", done.stdout)
        self.assertIn("edit-copy-symbolic: 3 fg px, 0 error px, 0 other px -> ok", done.stdout)
        self.assertIn("error symbolic: 3 error px, 0 fg px, 0 other px -> ok", done.stdout)

    def test_a_missing_name_fails(self):
        done = self._check(self._theme(kitty=""), "small")
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertRegex(done.stdout, r"kitty +128 MISSING")
        self.assertEqual(done.stdout.count("MISSING"), 1)

    def test_a_symbolic_with_a_colour_of_its_own_fails(self):
        done = self._check(self._theme(**{"edit-copy-symbolic": "#808080"}), "small")
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("edit-copy-symbolic: 0 fg px, 0 error px, 3 other px -> FAIL", done.stdout)
        self.assertIn("start-here-symbolic: 3 fg px, 0 error px, 0 other px -> ok", done.stdout)

    def test_an_error_in_the_plain_colour_fails(self):
        done = self._check(self._theme(**{"dialog-error-symbolic": "currentColor"}), "small")
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("error symbolic: 0 error px, 3 fg px, 0 other px -> FAIL", done.stdout)


if __name__ == "__main__":
    unittest.main()
