"""The fuzz corpus replays through the fuzz target's property, without Atheris.

Every seed and every input that once found a bug is kept in
fuzz/corpus/<target>/ and must pass, so a regression fails make check even
where no fuzzer is installed.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("fuzz_check_svgs", ROOT / "fuzz" / "fuzz_check_svgs.py")
target = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(target)


class FuzzCorpus(unittest.TestCase):
    def test_check_svgs_corpus_replays(self):
        seeds = sorted((ROOT / "fuzz" / "corpus" / "check_svgs").iterdir())
        self.assertGreater(len(seeds), 0)
        for seed in seeds:
            with self.subTest(seed=seed.name):
                target.check(seed.read_bytes())


if __name__ == "__main__":
    unittest.main()
