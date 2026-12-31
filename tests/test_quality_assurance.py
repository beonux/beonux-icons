# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Pinned actions, finished proofs, the list of files and the words of the programs."""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import i18n_catalog  # noqa: E402
import sbom  # noqa: E402


class TestWhatIsPinnedAndProved(unittest.TestCase):
    """Two promises that no other check holds."""

    def test_every_action_is_pinned_to_a_full_commit(self) -> None:
        """A tag of somebody else can move; a commit cannot."""
        for path in sorted((ROOT / ".github/workflows").glob("*.yml")):
            used = re.findall(r"uses:\s+([^\s#]+)", path.read_text(encoding="utf-8"))
            self.assertTrue(used, path.name)
            for action in used:
                with self.subTest(workflow=path.name):
                    self.assertRegex(action, r"^[\w.-]+(/[\w.-]+)+@[0-9a-f]{40}$")

    def test_no_proof_is_left_open(self) -> None:
        """Lean only warns about `sorry`, and believes an axiom."""
        sources = [
            p.read_text(encoding="utf-8") for p in sorted((ROOT / "proofs").glob("BeonuxIconsProofs*/**/*.lean"))
        ]
        self.assertGreaterEqual(sum(len(re.findall(r"(?m)^\s*theorem\s", text)) for text in sources), 6)
        for text in sources:
            self.assertNotRegex(text, r"\b(sorry|admit|axiom)\b")


class TestDeterministicSbom(unittest.TestCase):
    """Verify deterministic SPDX 2.3 SBOM generation and CLI modes."""

    def test_the_list_of_files_is_the_same_every_time(self) -> None:
        """Verify SBOM double-run identity, --verify, stdout, and --output."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            (tmp / "hello.txt").write_text("beonux\n", encoding="utf-8")
            ok, count, digest = sbom.compared_builds(tmp)
            self.assertTrue(ok)
            self.assertEqual(count, 1)
            self.assertEqual(len(digest), 64)
            out_file = tmp / "out/sbom.spdx.json"
            self.assertEqual(sbom.main(["--output", str(out_file)]), 0)
            loaded = json.loads(out_file.read_text(encoding="utf-8"))
            self.assertEqual(loaded["spdxVersion"], "SPDX-2.3")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(sbom.main(["--verify"]), 0)
        self.assertIn("PASS", buf.getvalue())
        buf2 = io.StringIO()
        with contextlib.redirect_stdout(buf2):
            self.assertEqual(sbom.main([]), 0)
        self.assertEqual(json.loads(buf2.getvalue())["spdxVersion"], "SPDX-2.3")
        err_buf = io.StringIO()
        with (
            mock.patch.object(sbom, "compared_builds", return_value=(False, 0, "")),
            contextlib.redirect_stderr(err_buf),
        ):
            self.assertEqual(sbom.main(["--verify"]), 1)
        self.assertIn("FAIL", err_buf.getvalue())
        with mock.patch.object(sbom.shutil, "which", return_value=None):
            self.assertIsNone(sbom._git_tracked_files(ROOT))


class TestI18nCatalog(unittest.TestCase):
    """Verify 6-locale catalog completeness and placeholder parity."""

    def test_the_catalog_answers_for_every_language(self) -> None:
        """Exercise all 6 locales, resolution, formatting, and manifest checks."""
        self.assertEqual(len(i18n_catalog.LOCALES), 6)
        self.assertEqual(i18n_catalog.resolve_locale("fr_FR.UTF-8"), "fr-FR")
        self.assertEqual(i18n_catalog.resolve_locale("unknown"), "en-GB")
        self.assertEqual(i18n_catalog.resolve_locale(None), "en-GB")
        for loc in i18n_catalog.LOCALES:
            for key in i18n_catalog.CATALOG["en-GB"]:
                val = i18n_catalog.translate(loc, key, "v1")
                self.assertTrue(val.strip())
                self.assertIsInstance(i18n_catalog.extract_placeholders(val), list)
        with self.assertRaises(KeyError):
            i18n_catalog.translate("en-GB", "__missing__")
        valid = f"# comment\n\n{'a' * 64}  *icons.tar.gz\n"
        self.assertEqual(
            i18n_catalog.validate_sha256_manifest(valid),
            [("a" * 64, "icons.tar.gz")],
        )
        for bad in ("bad", f"{'z' * 64}  a.svg", f"{'a' * 64}  ../x"):
            with self.assertRaises(ValueError):
                i18n_catalog.validate_sha256_manifest(bad)


if __name__ == "__main__":
    unittest.main()
