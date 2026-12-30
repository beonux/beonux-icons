# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""The check on the README: its headings, its links and its pictures."""

import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tests.programs import run

CHECK = Path(__file__).parents[1] / "scripts/check_readme.py"


class ReadmeTests(unittest.TestCase):
    """The README here is right, and each fault in a copy is named."""

    def setUp(self):
        """A copy of the pages; everything else is only linked to."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for path in CHECK.parents[1].iterdir():
            if path.name not in ("README.md", "docs"):
                (self.root / path.name).symlink_to(path)
        (self.root / "docs").mkdir()
        for path in (CHECK.parents[1] / "docs").iterdir():
            (self.root / "docs" / path.name).symlink_to(path)
        shutil.copy(CHECK.parents[1] / "README.md", self.root)

    def answer(self):
        """What the check says."""
        return run(CHECK, cwd=self.root).stderr

    def test_every_fault_is_named(self):
        """And without one it says nothing."""
        self.assertEqual(self.answer(), "")
        page = self.root / "README.md"
        right = page.read_text(encoding="utf-8")
        for old, new, words in (
            ("## Install", "## Setup", "heading order"),
            (r"\Z", "{{NAME}}", "Unfilled"),
            (r"\Z", "[a](#nowhere)", "Missing README target #nowhere"),
            (r"\Z", "[a](docs/NOWHERE.md)", "Missing README target docs/NOWHERE.md"),
            (r"\Z", "<img >", "Check logo"),
        ):
            with self.subTest(words=words):
                page.write_text(re.sub(old, new, right, count=1), encoding="utf-8")
                self.assertIn(words, self.answer())
        page.write_text(right, encoding="utf-8")
        guide = self.root / "docs/BENCHMARKS.md"
        guide.unlink()
        guide.write_text("[a](https://beonux.com) [b](NOWHERE.md)", encoding="utf-8")
        self.assertIn("Missing link in docs/BENCHMARKS.md to NOWHERE.md", self.answer())


class TestFigures(unittest.TestCase):
    """The README counts what is in the themes."""

    def test_the_readme_counts_the_files_that_are_there(self):
        """Files, symlinks and their size. The limits of time and archive are in `make bench`."""
        root = Path(__file__).resolve().parents[1]
        found = [path for path in (root / "themes").rglob("*") if path.is_symlink() or path.is_file()]
        links = sum(path.is_symlink() for path in found)
        size = sum(path.stat().st_size for path in found if not path.is_symlink()) / 1e6
        words = f"hold {len(found) - links:,} files and {links:,} symlinks, {size:.0f} MB;"
        self.assertIn(words, (root / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
