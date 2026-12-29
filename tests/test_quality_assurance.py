# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Supply-chain, observability, SBOM, i18n, and governance verification tests."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import i18n_catalog  # noqa: E402
import observability  # noqa: E402
import sbom  # noqa: E402


class TestObservabilityAndGovernance(unittest.TestCase):
    """Verify telemetry, governance documents, and workflow pinning."""

    def test_the_report_program_prints_what_it_collected(self) -> None:
        """Verify collect_telemetry, parse_telemetry_json, and CLI output."""
        data = observability.collect_telemetry(ROOT)
        self.assertEqual(data["schema"], "beonux.telemetry.v1")
        self.assertTrue(data["lean_sorry_free"])
        self.assertTrue(data["security_proofs"])
        self.assertTrue(data["workflows_sha_pinned"])
        self.assertTrue(data["reuse_present"])
        self.assertTrue(data["licenses_dir"])
        self.assertTrue(data["sbom_generator"])
        self.assertTrue(data["architecture_doc"])
        self.assertTrue(data["threat_model_doc"])
        self.assertTrue(data["runbook_doc"])
        self.assertGreaterEqual(int(data["lean_theorems"]), 18)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(observability.main(["--compact"]), 0)
        parsed = observability.parse_telemetry_json(buf.getvalue())
        self.assertEqual(parsed["repository"], "beonux-icons")
        with self.assertRaises(ValueError):
            observability.parse_telemetry_json('{"schema": "bad"}')

    def test_open_proofs_and_loose_workflows_are_reported(self) -> None:
        """Exercise sorry detection and unpinned/empty workflow checks."""
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            self.assertEqual(observability.workflow_count_and_pinning(tmp), (0, False))
            wf_dir = tmp / ".github/workflows"
            wf_dir.mkdir(parents=True)
            (wf_dir / "a.yml").write_text("name: a\n", encoding="utf-8")
            self.assertEqual(observability.workflow_count_and_pinning(tmp), (1, False))
            (wf_dir / "a.yml").write_text(
                "permissions:\n  contents: read\nuses: actions/checkout@v4\n",
                encoding="utf-8",
            )
            self.assertEqual(observability.workflow_count_and_pinning(tmp), (1, False))
            pdir = tmp / "proofs"
            pdir.mkdir()
            (pdir / "Bad.lean").write_text("theorem x : True := sorry\n", encoding="utf-8")
            self.assertEqual(observability.count_lean_theorems(tmp), (1, False))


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
