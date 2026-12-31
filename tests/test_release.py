"""scripts/release.py blocks a bad release and writes the notes; nothing is published.

Git runs for real, in a small repository made in a temporary folder with no
remote. The signature is made and checked by a stand-in for gpg, and gh is a
stand-in that answers from files.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

from scripts import release
from tests.programs import run, stand_in

TAG = "v0.0.2"
REPO = f"repos/{release.REPO}"
SITE = f"https://github.com/{release.REPO}"
# Git asks for a signature with -bsau, and for a check with --verify.
GPG = """case "$*" in
  *--verify*) cat > /dev/null; printf '[GNUPG:] %s\\n' NEWSIG 'GOODSIG 1 Tester' TRUST_ULTIMATE ;;
  *) cat > /dev/null; echo '[GNUPG:] SIG_CREATED ' >&2
     printf -- '-----BEGIN PGP SIGNATURE-----\\n\\nabcd\\n-----END PGP SIGNATURE-----\\n' ;;
esac
"""
# Answer from the file named after the arguments, with every other sign made a dash.
GH = """name=$(printf %s "$*" | tr -c 'A-Za-z0-9' -)
printf '%s\\n' "$*" >> "${0%/*}/log"
cat "${0%/*}/$name" 2> /dev/null || { echo "gh: no answer for $*" >&2; exit 1; }
"""
FILES = {
    "pyproject.toml": '[project]\nversion = "0.0.2"\n',
    "CITATION.cff": "version: 0.0.2\n",
    "CHANGELOG.md": "## [0.0.2] - 2026-12-20\n",
    f".github/releases/{TAG}.md": "Read by hand.\n\n* **More icons**: 62 of them.\n",
}


class Repository(unittest.TestCase):
    """A small repository with one release behind it, and the stand-ins."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tools, self.root = Path(folder.name, "tools"), Path(folder.name, "repo")
        self.root.mkdir()
        stand_in(self.tools, "gh", GH)
        gpg = stand_in(self.tools, "gpg", GPG)
        env = {
            "PATH": f"{self.tools}{os.pathsep}{os.environ['PATH']}",
            "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_SYSTEM": os.devnull,
        }
        for patcher in (mock.patch.dict(os.environ, env), mock.patch.object(release, "ROOT", self.root)):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.git("init", "-q", "-b", "main")
        for key, value in {"user.name": "Tester", "user.email": "tester@example.com", "gpg.program": str(gpg)}.items():
            self.git("config", key, value)
        self.commit("feat: begin", {})
        self.git("tag", "v0.0.1")
        self.commit("feat: draw more", FILES)
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def git(self, *argv: str) -> str:
        """Run git in the small repository."""
        done = subprocess.run(  # noqa: S603 - fixed words, a temporary repository
            ["git", *argv],  # noqa: S607
            cwd=self.root,
            capture_output=True,
            text=True,
            check=True,
        )
        return done.stdout.strip()

    def commit(self, subject: str, files: dict[str, str]) -> str:
        """Commit `files`; return the commit."""
        for name, text in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-q", "--allow-empty", "-m", subject)
        return self.git("rev-parse", "HEAD")

    def tag(self, *how: str, message: str = f"beonux-icons {TAG}") -> None:
        """Put TAG, signed unless `how` says otherwise, on the current commit."""
        self.git("tag", "-f", *(how or ("-s", "-u", "tester")), "-m", message, TAG)


class Asked(Repository):
    """Ask release.py, with gh answering."""

    def answer(self, asked: str, reply: object) -> None:
        """What gh says when it is asked `asked`."""
        name = "".join(c if c.isascii() and c.isalnum() else "-" for c in asked)
        (self.tools / name).write_text(json.dumps(reply), encoding="utf-8")

    def program(self, *argv: str) -> tuple[int, str, str]:
        """Run release.py's main; return its status, output and complaint."""
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
            status = release.main(list(argv))
        return status, out.getvalue(), err.getvalue()


class Preflight(Asked):
    def blocked(self, words: str, *more: str) -> None:
        """The preflight must fail and say `words`."""
        status, out, err = self.program("preflight", TAG, *more)
        self.assertEqual((status, out), (1, ""))
        self.assertIn(words, err)

    def test_a_good_tag_is_ready(self):
        self.tag()
        self.assertEqual(self.program("preflight", TAG), (0, f"preflight: {TAG} is ready to release\n", ""))

    def test_a_tag_that_is_not_signed_annotated_named_and_on_main_is_blocked(self):
        self.blocked(f"git cat-file -t {TAG}: ")  # there is no tag
        self.git("tag", TAG)
        self.blocked("is a lightweight tag")
        self.tag("-a")
        self.blocked("no signature found")
        self.tag(message="Version two")
        self.blocked("message is 'Version two'; it must be 'beonux-icons v0.0.2'")
        self.git("checkout", "-q", "-b", "side")
        self.commit("feat: elsewhere", {})
        self.tag()
        self.blocked("git merge-base --is-ancestor")

    def test_every_version_carrier_must_name_the_version(self):
        for name, text in FILES.items():
            with self.subTest(name=name):
                self.commit("test: break it", {name: "0.0.1\n"})
                self.git("update-ref", "refs/remotes/origin/main", "HEAD")
                self.tag()
                self.blocked(f"{name} at {TAG} does not match")
                self.commit("test: mend it", {name: text})

    def test_a_change_without_a_version_blocks(self):
        self.commit("docs: tell of more", {"CHANGELOG.md": "## [Unreleased]\n\n- One.\n\n" + FILES["CHANGELOG.md"]})
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.tag()
        self.blocked(f"CHANGELOG.md at {TAG} has 1 entries under Unreleased")

    def test_an_open_alert_or_issue_blocks(self):
        self.tag()
        alerts = f"api {REPO}/dependabot/alerts?state=open&per_page=100"
        issues = f"issue list --repo {release.REPO} --state open --json number"
        self.blocked("gh: no answer", "--remote")
        self.answer(alerts, [{}])
        self.answer(issues, [{"number": 1}, {"number": 2}])
        self.blocked("1 open Dependabot alert(s) and 2 open issue(s)", "--remote")
        self.answer(alerts, [])
        self.answer(issues, [])
        self.assertEqual(self.program("preflight", TAG, "--remote")[0], 0)

    def test_a_name_that_is_no_release_tag_never_reaches_git(self):
        for argv in (("preflight", "main"), ("notes", "main", "--assets", str(self.root))):
            with self.subTest(argv=argv), mock.patch.object(release, "run", side_effect=AssertionError("git ran")):
                status, out, err = self.program(*argv)
                self.assertEqual((status, out), (1, ""))
                self.assertEqual(err, "release: main: a release tag is v<major>.<minor>.<patch>\n")


class Notes(Asked):
    def _pull(self, sha: str, number: int, author: str) -> None:
        """gh says that `sha` came with this pull request."""
        pull = {"title": f"feat: part {number}", "user": {"login": author}, "html_url": f"{SITE}/pull/{number}"}
        self.answer(f"api {REPO}/commits/{sha}/pulls", [pull])

    def test_the_notes_list_changes_newcomers_and_sums(self):
        second = self.git("rev-parse", "HEAD")
        third, fourth, fifth = (self.commit(f"feat: step {n}", {}) for n in (3, 4, 5))
        self.tag()
        self._pull(second, 7, "newcomer")
        self._pull(third, 7, "newcomer")  # two commits of one pull request are one line
        self._pull(fourth, 8, "regular")
        self.answer(f"api {REPO}/commits/{fifth}/pulls", [])
        said = {"author": None, "commit": {"message": "feat: step 5\n\nWhy."}, "html_url": f"{SITE}/commit/{fifth}"}
        self.answer(f"api {REPO}/commits/{fifth}", said)
        for author, total in (("newcomer", 1), ("regular", 9), ("unknown", 0)):
            query = f"api -X GET search/issues -f q=repo:{release.REPO} is:pr is:merged author:{author}"
            self.answer(query, {"total_count": total})
        assets = self.root / "assets"
        (assets / "folder").mkdir(parents=True)
        (assets / "b.txt").write_bytes(b"b")
        (assets / "a.txt").write_bytes(b"a")
        status, notes, err = self.program("notes", TAG, "--assets", str(assets))
        self.assertEqual((status, err), (0, ""))
        sums = "\n".join(f"{hashlib.sha256(name.encode()).hexdigest()}  {name}.txt" for name in "ab")
        self.assertEqual(
            notes,
            "## Highlights ⭐️\n\n* **More icons**: 62 of them.\n\n## What's Changed\n\n"
            f"* feat: part 7 by @newcomer in {SITE}/pull/7\n"
            f"* feat: part 8 by @regular in {SITE}/pull/8\n"
            f"* feat: step 5 by @unknown in {SITE}/commit/{fifth}\n\n"
            f"## New Contributors\n\n* @newcomer made their first contribution in {SITE}/pull/7\n\n"
            "## Checksums\n\nSHA-256 of every asset attached to this release:\n\n"
            f"```text\n{sums}\n```\n\n**Full Changelog**: {SITE}/compare/v0.0.1...{TAG}\n",
        )

    def test_the_first_release_links_its_commits(self):
        self.assertIsNone(release.previous_tag("v0.0.1"))
        self.assertIsNone(release.previous_tag("v9.9.9"))
        first = self.git("rev-parse", "v0.0.1")
        self._pull(first, 1, "someone")
        entries = release.changes("v0.0.1", None)
        self.assertEqual(entries, [{"title": "feat: part 1", "author": "someone", "url": f"{SITE}/pull/1"}])
        notes = release.compose("v0.0.1", "* **First**: icons.", entries, [], "")
        self.assertIn(f"**Full Changelog**: {SITE}/commits/v0.0.1\n", notes)
        self.assertNotIn("New Contributors", notes)

    def test_notes_with_an_em_dash_are_refused(self):
        with self.assertRaisesRegex(release.PreflightError, "em dash"):
            release.compose("v0.0.1", "* **First** \N{EM DASH} icons.", [], [], "")

    def test_the_program_fails_with_a_reason(self):
        done = run("scripts/release.py", "preflight", "latest")
        self.assertEqual((done.returncode, done.stdout), (1, ""))
        self.assertIn("release: ", done.stderr)


class Trial(Asked):
    def test_a_trial_needs_no_tag_and_no_network(self):
        assets = self.root / "assets"
        assets.mkdir()
        (assets / "a.txt").write_bytes(b"a")
        status, said, err = self.program("try", "--assets", str(assets))
        self.assertEqual((status, err), (0, ""))
        self.assertIn("## What's Changed\n\nGitHub fills this in for a signed tag.\n", said)
        self.assertIn(f"{hashlib.sha256(b'a').hexdigest()}  a.txt", said)
        self.assertTrue(said.endswith("release: a trial of beonux-icons 0.0.2; nothing was signed or sent\n"))
        self.assertNotIn("before the tag", said)
        self.assertFalse((self.tools / "log").exists(), "gh was asked")
        self.commit(
            "docs: tell of more", {"CHANGELOG.md": "## [Unreleased]\n\n- One.\n- Two.\n\n" + FILES["CHANGELOG.md"]}
        )
        said = self.program("try", "--assets", str(assets))[1]
        self.assertIn("before the tag, 2 entries of CHANGELOG.md move from Unreleased to 0.0.2", said)

    def test_only_a_trial_takes_a_changelog_without_a_day(self):
        self.commit("docs: no day yet", {"CHANGELOG.md": "## [0.0.2] - Unreleased\n"})
        assets = self.root / "assets"
        assets.mkdir()
        status, said, _ = self.program("try", "--assets", str(assets))
        self.assertEqual(status, 0)
        self.assertIn("before the tag, CHANGELOG.md gets the day of the release", said)
        with self.assertRaisesRegex(release.PreflightError, "CHANGELOG.md at HEAD does not match"):
            release.check_versions(TAG, "HEAD")

    def test_a_trial_stops_at_a_wrong_version(self):
        self.commit("test: break it", {"CITATION.cff": "version: 0.0.1\n"})
        status, _, err = self.program("try", "--assets", str(self.root))
        self.assertEqual(status, 1)
        self.assertIn("CITATION.cff at HEAD does not match", err)

    def test_two_lists_of_parts_become_one(self):
        lists = []
        for number in ("1", "2"):
            path = self.root / f"{number}.json"
            path.write_text(json.dumps({"serialNumber": number, "metadata": {"timestamp": number}}), encoding="utf-8")
            self.assertEqual(self.program("steady", str(path)), (0, "", ""))
            lists.append(path.read_text(encoding="utf-8"))
        self.assertEqual(lists[0], lists[1])
        self.assertEqual(json.loads(lists[0]), {"metadata": {"timestamp": self.git("log", "-1", "--format=%cI")}})


if __name__ == "__main__":
    unittest.main()
