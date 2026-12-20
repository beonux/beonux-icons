#!/usr/bin/env python3
"""QA suite: 6-locale i18n, ClusterFuzzLite corpus replay, Lean 4 proofs & CI pinning."""

from __future__ import annotations

import ast
import glob
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "fuzz"))

import fuzz_i18n_and_manifest  # noqa: E402
import i18n_catalog  # noqa: E402


def _missing_docstrings(path: Path) -> list[str]:
    """Return missing docstrings for a single Python module."""
    rel = path.relative_to(ROOT).as_posix()
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=rel)
    missing = [f"{rel}:<module>"] if not ast.get_docstring(tree) else []
    for node in ast.walk(tree):
        is_def = isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        if is_def and not node.name.startswith("_") and not ast.get_docstring(node):
            missing.append(f"{rel}:{node.name}")
    return missing


class TestLocalizationAndFuzz(unittest.TestCase):
    """Verify 6-locale i18n completeness and ClusterFuzzLite corpus replay."""

    def test_six_locale_i18n(self):
        """Verify all 6 locales have non-empty translations and matching placeholders."""
        self.assertEqual(len(i18n_catalog.LOCALES), 6)
        self.assertEqual(i18n_catalog.resolve_locale(None), "en-GB")
        for loc in i18n_catalog.LOCALES:
            self.assertEqual(i18n_catalog.resolve_locale(loc), loc)
            self.assertEqual(i18n_catalog.resolve_locale(i18n_catalog.POSIX_LOCALES[loc]), loc)
        for key, base_tpl in i18n_catalog.CATALOG["en-GB"].items():
            base_ph = i18n_catalog.extract_placeholders(base_tpl)
            for loc in i18n_catalog.LOCALES:
                tpl = i18n_catalog.CATALOG[loc][key]
                self.assertNotIn("Beonux", tpl)
                self.assertEqual(i18n_catalog.extract_placeholders(tpl), base_ph)
                self.assertIn("0.0.1", i18n_catalog.translate(loc, key, "0.0.1"))

    def test_manifest_and_fuzz_corpus(self):
        """Verify SHA-256 manifest validator and replay fuzz seeds."""
        valid = "a" * 64 + "  beonux_0.0.1.zst\n"
        self.assertEqual(i18n_catalog.validate_sha256_manifest(valid), [("a" * 64, "beonux_0.0.1.zst")])
        for bad in ("short  a.zst", "a" * 64 + "  ../escape.zst", "a" * 64 + "  /etc/passwd"):
            with self.assertRaises(ValueError):
                i18n_catalog.validate_sha256_manifest(bad)
        for seed in sorted((ROOT / "fuzz/corpus/i18n_and_manifest").iterdir()):
            fuzz_i18n_and_manifest.check(seed.read_bytes())


class TestLeanAndSecurity(unittest.TestCase):
    """Verify Lean 4 proofs, SHA-pinned CI workflows, and script/fuzz docstrings."""

    def test_lean4_proofs_sorry_free(self):
        """Verify Lean 4 project has zero sorry/admit/axiom escapes and >= 8 theorems."""
        tc = (ROOT / "proofs/lean-toolchain").read_text(encoding="utf-8").strip()
        self.assertRegex(tc, r"^leanprover/lean4:v\d+\.\d+\.\d+$")
        lean_files = sorted(glob.glob(str(ROOT / "proofs/**/*.lean"), recursive=True))
        self.assertGreaterEqual(len(lean_files), 4)
        theorems = 0
        for lf in lean_files:
            src = Path(lf).read_text(encoding="utf-8")
            self.assertNotRegex(src, r"\b(sorry|admit|axiom)\b")
            theorems += len(re.findall(r"^\s*theorem\s+\w+", src, re.MULTILINE))
        self.assertGreaterEqual(theorems, 8)
        self.assertIn("leanprover/lean-action@", (ROOT / ".github/workflows/lean.yml").read_text(encoding="utf-8"))

    def test_workflows_sha_pinned_and_docs_complete(self):
        """Verify all workflows are SHA-pinned and scripts/fuzz have 100% docstrings."""
        uses_re = re.compile(r"uses:\s+([^\s#]+)")
        sha_re = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_./-]+)?@[0-9a-f]{40}$")
        for wf in sorted(glob.glob(str(ROOT / ".github/workflows/*.yml"))):
            body = Path(wf).read_text(encoding="utf-8")
            self.assertIn("permissions:", body, wf)
            for m in uses_re.finditer(body):
                self.assertRegex(m.group(1), sha_re, f"unpinned action in {wf}")
        missing = [
            item
            for folder in ("scripts", "fuzz")
            for p in sorted((ROOT / folder).glob("*.py"))
            for item in _missing_docstrings(p)
        ]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
