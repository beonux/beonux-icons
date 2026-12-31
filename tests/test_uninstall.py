"""What `make uninstall` takes away, and what it leaves."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import uninstall  # noqa: E402


class UninstallTests(unittest.TestCase):
    """A small theme, installed beside things of other people."""

    def setUp(self) -> None:
        """One theme with a file and a link, and the same installed."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.themes, self.place = Path(folder.name, "themes"), Path(folder.name, "icons")
        for base in (self.themes, self.place):
            (base / "beonux/apps").mkdir(parents=True)
            (base / "beonux/apps/clock.svg").write_text("<svg/>", encoding="utf-8")
            (base / "beonux/apps/time.svg").symlink_to("clock.svg")
            (base / "beonux/24").symlink_to("apps")

    def left(self) -> list[str]:
        """Everything that is still there."""
        return sorted(str(path.relative_to(self.place)) for path in self.place.rglob("*"))

    def test_nothing_of_ours_is_left_and_a_second_time_is_quiet(self) -> None:
        """The folder of all icon themes itself is not ours."""
        self.assertEqual(uninstall.take_out(self.place, self.themes), 3)
        self.assertEqual(self.left(), [])
        self.assertTrue(self.place.is_dir())
        self.assertEqual(uninstall.take_out(self.place, self.themes), 0)

    def test_what_others_put_there_stays(self) -> None:
        """Another theme, and a picture that a person laid into ours."""
        (self.place / "Papirus").mkdir()
        (self.place / "beonux/apps/mine.svg").write_text("<svg/>", encoding="utf-8")
        uninstall.take_out(self.place, self.themes)
        self.assertEqual(self.left(), ["Papirus", "beonux", "beonux/apps", "beonux/apps/mine.svg"])

    def test_a_link_to_a_folder_elsewhere_is_not_followed_empty(self) -> None:
        """A person may keep the themes in another place and link them."""
        elsewhere = self.place.parent / "elsewhere"
        elsewhere.mkdir()
        (self.place / "beonux/24").unlink()
        (self.place / "beonux/24").symlink_to(elsewhere)
        uninstall.take_out(self.place, self.themes)
        self.assertTrue(elsewhere.is_dir())

    def test_a_folder_has_to_be_named(self) -> None:
        """An empty name would mean the folder where one stands."""
        for words in ([], [""], ["a", "b"]):
            with contextlib.redirect_stderr(io.StringIO()) as said:
                self.assertEqual(uninstall.main(words), 2)
            self.assertIn("usage", said.getvalue())
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(uninstall.main([str(self.place)]), 0)
        self.assertIn("0 files", said.getvalue())


if __name__ == "__main__":
    unittest.main()
