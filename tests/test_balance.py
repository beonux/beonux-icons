"""The shell drawings keep their golden proportions, and the proof stays theirs."""

import unittest
from pathlib import Path

from beonux_icons import balance

FACTS = Path(__file__).resolve().parents[1] / "proofs/BeonuxIconsProofs/ShellFacts.lean"


class TestBalance(unittest.TestCase):
    def test_every_drawing_is_accounted_for(self):
        """Each drawing has golden parts, or a stated reason for having none."""
        self.assertFalse(set(balance.GOLDEN) & set(balance.INHERITED))
        self.assertEqual(set(balance.GOLDEN) | set(balance.INHERITED), set(balance.drawings()))

    def test_proof_matches_the_drawings(self):
        """Lean checks these figures, so they must be the current ones."""
        self.assertEqual(FACTS.read_text(encoding="utf-8"), balance.lean_source(), "run make balance")


if __name__ == "__main__":
    unittest.main()
