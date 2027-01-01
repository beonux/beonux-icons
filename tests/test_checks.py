"""The check scripts accept this repository, and name each fault in a broken copy."""

from __future__ import annotations

import io
import json
import re
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from beonux_icons import balance
from scripts import check_deps, check_inventory
from tests.programs import run
from tools import coverage as name_coverage

ROOT = Path(__file__).resolve().parents[1]
FIGURE = """```mermaid
flowchart TB
  A --> B
```

Figure 1. A picture.

Legend: a line is a step.

Terms & units: none.
"""


class InFolder(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def write(self, name: str, text: str) -> Path:
        """Write one file of the small repository."""
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path


class Dependencies(InFolder):
    def test_the_count_must_be_the_baseline(self):
        names = ("beonux-icons", "one", "two")
        self.write("uv.lock", "".join(f'[[package]]\nname = "{name}"\n' for name in names))
        for allowed, status, words in (
            (1, 1, "2 locked packages, baseline 1; a new one needs approval by name"),
            (3, 1, "2 locked packages, below baseline 3; lower the baseline to 2"),
            (2, 0, "2 locked packages, at baseline"),
        ):
            self.write("dependency-baseline.json", json.dumps({"python": allowed}))
            with mock.patch.object(check_deps, "ROOT", self.root), redirect_stdout(io.StringIO()) as out:
                self.assertEqual(check_deps.main(), status)
                self.assertEqual(check_deps.locked(), ["one", "two"])
            self.assertEqual(out.getvalue(), f"dependencies: {words}\n")

    def test_the_packages_here_are_at_the_baseline(self):
        done = run("scripts/check_deps.py")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


class Diagrams(InFolder):
    def _check(self) -> str:
        """What the check complains about in the small repository."""
        done = run(ROOT / "scripts" / "check-diagrams.py", cwd=self.root)
        self.assertEqual(done.returncode == 0, not done.stderr, done.stderr)
        return done.stderr

    def test_every_fault_the_standard_names_is_found(self):
        self.write(".standards-version", f"v0.0.27\n{'a' * 40}\n")
        self.write("build/old.md", "┌┐")  # not a page of ours
        self.write("docs/page.md", FIGURE)
        self.assertEqual(self._check(), "")
        for old, new, words in (
            ("flowchart TB", "pie", "diagram 1 is not a kind"),
            ("A --> B", "style A stroke-dasharray:5", "dashed border"),
            ("Legend:", "Key:", "lacks 'Legend:'"),
            ("Figure 1. ", "Figure 2. ", "lacks 'Figure 1.'"),
            ("A --> B\n```", "A --> B", "has no end"),
            ("a line is a step", "┌┐", "drawn with characters"),
        ):
            with self.subTest(words=words):
                self.assertIn(old, FIGURE)
                self.write("docs/page.md", FIGURE.replace(old, new, 1))
                self.assertIn(words, self._check())

    def test_the_standard_must_be_pinned(self):
        self.write(".standards-version", "latest\n")
        self.assertIn(".standards-version needs a release and its commit", self._check())


class InertDrawings(InFolder):
    def test_a_live_drawing_fails_and_a_link_is_not_read_twice(self):
        good = self.write("good.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>')
        (self.root / "alias.svg").symlink_to(good.name)
        done = run("scripts/check_svgs.py", self.root)
        self.assertEqual((done.returncode, done.stdout), (0, "svgs: 1 files, 0 with forbidden content\n"))
        bad = self.write("bad.svg", '<svg xmlns="http://www.w3.org/2000/svg" onload="x()"/>')
        done = run("scripts/check_svgs.py", self.root)
        self.assertEqual(done.returncode, 1)
        self.assertEqual(done.stdout, f"{bad}: event handler\nsvgs: 2 files, 1 with forbidden content\n")

    def test_a_drawing_must_be_whole_and_unstyled(self):
        ns = 'xmlns="http://www.w3.org/2000/svg"'
        for text, words in (
            (f"<svg {ns}>", "not well-formed XML"),
            (f"<svg {ns} xmlns:a='b' a:c='d'/>", "foreign attribute"),
        ):
            path = self.write("odd.svg", text)
            self.assertIn(f"{path}: {words}", run("scripts/check_svgs.py", self.root).stdout)

    def test_an_empty_folder_fails(self):
        self.assertEqual(run("scripts/check_svgs.py", self.root).returncode, 1)


class Reports(InFolder):
    """The programs that write a committed file write that file."""

    def test_the_name_report_is_the_committed_one(self):
        done = run("-m", "tools.coverage")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout, (ROOT / "docs" / "COVERAGE.md").read_text(encoding="utf-8"))

    def test_every_page_gives_the_counted_numbers(self):
        report = (ROOT / "docs" / "COVERAGE.md").read_text(encoding="utf-8")
        counted = {kind: n for n, kind in re.findall(r"\*\*([\d,]+)\*\* (?:icon )?(drawings|aliases|names)", report)}
        self.assertEqual(set(counted), {"drawings", "aliases", "names"})
        for page in ("README.md", "docs/ARCHITECTURE.md", "docs/COMPARISON.md", "docs/guidelines/sizes-and-naming.md"):
            said = re.findall(r"(\d[\d,]*) (drawings|aliases|names)\b", (ROOT / page).read_text(encoding="utf-8"))
            with self.subTest(page=page):
                self.assertTrue(said)
                self.assertEqual([(counted[kind], kind) for _, kind in said], said)

    def test_a_missing_name_is_listed(self):
        want = name_coverage._read_data("reference-inventory.json")
        ctx = next(c for c in sorted(want) if c != "apps")
        text = name_coverage.report(self.root)
        self.assertIn("The theme answers **0** icon names in all.", text)
        self.assertIn(f"## Not covered: {ctx}\n", text)
        self.assertNotIn("## Not covered: apps\n", text)
        first = next(iter(v for k, v in name_coverage._read_data("required-beonux.json").items() if k[0] != "_"))
        self.assertIn(f"| {', '.join(f'`{name}`' for name in first)} |", text)

    def test_the_proof_figures_are_printed(self):
        done = run("-m", "beonux_icons.balance")
        self.assertEqual((done.returncode, done.stdout), (0, balance.lean_source()), done.stderr)

    def test_the_bill_of_materials_is_json(self):
        done = run("scripts/sbom.py")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["spdxVersion"], "SPDX-2.3")

    def test_the_inventory_names_everything_from_others(self):
        done = run("scripts/check_inventory.py")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("each with its reason", done.stdout)

    def test_the_inventory_finds_a_missing_an_idle_and_an_empty_line(self):
        used = check_inventory.used_by(
            {
                "pyproject.toml": '[project]\ndependencies = ["a==1"]\n[dependency-groups]\ndev = ["b>=2"]\n',
                "Makefile": "MDLINT := c-cli@1.2\nEPOCH := now\n",
                ".github/workflows/x.yml": "      - uses: d/e/f@0\n      - run: pipx install g==1\n"
                "      - run: pipx inject g h==2\n",
                ".devcontainer/Dockerfile": "FROM i/j:26.04@sha256:0\n",
                "README.md": "uses: not/this@0\n",
            }
        )
        self.assertEqual(used, {"a", "b", "c-cli", "d/e", "g", "h", "i/j"})
        page = "| `a` | It draws the lines. |\n| `b` | Lint. |\n| `old` | It was here once. |\n"
        self.assertEqual(
            check_inventory.faults_in(page, {"a", "b", "new"}),
            [
                "new has no line in docs/DEPENDENCIES.md",
                "old is in docs/DEPENDENCIES.md, and nothing uses it",
                "b has no reason",
            ],
        )


class Installation(unittest.TestCase):
    def test_every_theme_is_installed_as_it_is_here(self):
        """Whoever builds an image gives a DESTDIR."""
        done = run("scripts/check_install.py")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn(" files and links, 0 of them different", done.stdout)


class LineCoverage(InFolder):
    def test_a_line_that_never_runs_is_a_fault(self):
        """A program that a test starts is measured too."""
        self.write("tool", "#!/usr/bin/env python3\nimport sys\ndef more():\n    return 1\nprint(len(sys.argv))\n")
        self.write("other", "echo not Python\n")
        started = "        subprocess.run([sys.executable, 'tool'], check=True)\n"
        head = "import subprocess, sys, unittest\nclass T(unittest.TestCase):\n    def test_it(self):\n"
        self.write("tests/test_tool.py", head + started)
        for argv in (("init", "-q"), ("add", ".")):
            subprocess.run(["git", *argv], cwd=self.root, check=True)  # noqa: S603, S607 - a temporary repository
        for floor, status in (("100", 1), ("70", 0)):
            done = run("scripts/coverage.py", floor, self.root)
            self.assertEqual(done.returncode, status, done.stderr)
            self.assertIn("[coverage] tool: 1 of 4 lines never run: [4]\n", done.stdout)
            self.assertIn(f"[coverage] 75.00% of 4 lines, at least {floor}% needed\n", done.stdout)
        self.write("tests/test_tool.py", head + started + "        self.fail('broken')\n")
        self.assertEqual(run("scripts/coverage.py", "0", self.root).returncode, 1)  # a failing test always fails


if __name__ == "__main__":
    unittest.main()
