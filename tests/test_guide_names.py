"""The theme answers every name in the Design Guidelines' Icon name reference.

data/guide-icon-names.json lists them; the guide says every name has a
-symbolic twin. The committed themes/beonux is checked, which make
themes-check holds to the generator.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes" / "beonux"


class GuideNames(unittest.TestCase):
    def test_every_guide_name_and_its_symbolic_twin_is_answered(self):
        names = json.loads((ROOT / "data" / "guide-icon-names.json").read_text())["names"]
        have = {p.stem for p in THEME.rglob("*.svg")}
        missing = sorted(n for n in names for k in (n, f"{n}-symbolic") if k not in have)
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
