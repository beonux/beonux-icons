"""The check on how pages write the name Beonux."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).parents[1] / "scripts/check_name.py"


class NameTests(unittest.TestCase):
    """It names a page, a line and a spelling, and nothing that is right."""

    def answer(self, folder):
        """What the check says about a repository."""
        done = subprocess.run(  # noqa: S603 - this repository's own program
            [sys.executable, CHECK], cwd=folder, capture_output=True, text=True, check=False
        )
        return done.stderr

    def test_every_page_here_writes_the_name_beonux(self):
        """Every page of this repository is right."""
        self.assertEqual(self.answer(CHECK.parents[1]), "")

    def test_a_page_with_the_name_in_small_letters_is_a_fault(self):
        """Code and rules for agents are left alone."""
        with tempfile.TemporaryDirectory() as folder:
            page = "Beonux\n`beonux` is a command.\n\nStart beonux now.\n"
            (Path(folder) / "README.md").write_text(page, encoding="utf-8")
            (Path(folder) / "AGENTS.md").write_text(page, encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=folder, check=True)  # noqa: S607 - fixed words
            subprocess.run(["git", "add", "."], cwd=folder, check=True)  # noqa: S607 - fixed words
            self.assertEqual(self.answer(folder), "Write the name Beonux:\nREADME.md:4: beonux\n")


if __name__ == "__main__":
    unittest.main()
