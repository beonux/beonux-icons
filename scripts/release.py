#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Release preflight and release notes, as AGENTS.md section 3 requires.

`preflight TAG` blocks a release unless the tag is annotated, signed by a key
in KEYS.asc, says `beonux-icons vX.Y.Z` on its first line, points at a commit on
main, and every version carrier names that version. With `--remote` it also
requires zero open Dependabot alerts and zero open issues, through `gh`; run
it so before pushing the tag.

`notes TAG --assets DIR` prints the release notes: the hand-written
Highlights from .github/releases/TAG.md, then What's Changed, New
Contributors, the SHA-256 of every file in DIR (the assets the release
attaches, SHA256SUMS and its signature included) and the Full Changelog link.

`try --assets DIR` is the trial of both before there is a tag, on the last
commit: it needs no network and sends nothing. `steady FILE` takes the time and
the random number out of a CycloneDX list, so that two builds give one file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "beonux-icons"
REPO = "beonux/beonux-icons"
TAG = re.compile(r"^v(\d+\.\d+\.\d+)$")


class PreflightError(Exception):
    """A release-blocking failure."""


def run(*argv: str) -> str:
    """Run a fixed git or gh command in ROOT; return stdout, or raise on failure."""
    exe = shutil.which(argv[0]) or argv[0]
    # The argv is built from fixed words and the tag, which TAG has validated.
    result = subprocess.run([exe, *argv[1:]], cwd=ROOT, capture_output=True, text=True, check=False)  # noqa: S603
    if result.returncode != 0:
        raise PreflightError(f"{' '.join(argv)}: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def version_of(tag: str) -> str:
    """The version in a release tag, `v0.0.3` -> `0.0.3`; raise on any other shape."""
    match = TAG.match(tag)
    if not match:
        raise PreflightError(f"{tag}: a release tag is v<major>.<minor>.<patch>")
    return match.group(1)


def check_tag(tag: str) -> None:
    """Annotated, signed by KEYS.asc, message `beonux-icons vX.Y.Z`, on main."""
    if run("git", "cat-file", "-t", tag).strip() != "tag":
        raise PreflightError(f"{tag} is a lightweight tag; release tags are annotated")
    run("git", "-c", f"gpg.ssh.allowedSignersFile={ROOT / 'KEYS.asc'}", "tag", "-v", tag)
    subject = run("git", "tag", "-l", "--format=%(contents:subject)", tag).strip()
    if subject != f"{PROJECT} {tag}":
        raise PreflightError(f"{tag} message is {subject!r}; it must be {PROJECT + ' ' + tag!r}")
    run("git", "merge-base", "--is-ancestor", f"{tag}^{{commit}}", "origin/main")


def check_versions(tag: str, at: str, day: str = r"\d{4}-\d{2}-\d{2}") -> None:
    """Every version carrier at the commit `at` names the tag's version, and the changelog its day."""
    version = version_of(tag)
    carriers = {
        "pyproject.toml": rf'(?m)^version = "{re.escape(version)}"$',
        "CITATION.cff": rf"(?m)^version: {re.escape(version)}$",
        "CHANGELOG.md": rf"(?m)^## \[{re.escape(version)}\] - (?:{day})$",
        f".github/releases/{tag}.md": r"(?m)^\* \*\*",
    }
    for path, pattern in carriers.items():
        text = run("git", "show", f"{at}:{path}")
        if not re.search(pattern, text):
            raise PreflightError(f"{path} at {at} does not match {pattern}")


def left_out(at: str) -> int:
    """How many entries of the changelog have no version yet, so the release would not name them."""
    changelog = run("git", "show", f"{at}:CHANGELOG.md")
    waiting = re.search(r"(?ms)^## \[Unreleased\]\n(.*?)(?=^## |\Z)", changelog)
    return len(re.findall(r"(?m)^[-*] ", waiting.group(1))) if waiting else 0


def check_remote() -> None:
    """Zero open Dependabot alerts and zero open issues (AGENTS.md section 0)."""
    alerts = json.loads(run("gh", "api", f"repos/{REPO}/dependabot/alerts?state=open&per_page=100"))
    issues = json.loads(run("gh", "issue", "list", "--repo", REPO, "--state", "open", "--json", "number"))
    if alerts or issues:
        raise PreflightError(f"{len(alerts)} open Dependabot alert(s) and {len(issues)} open issue(s)")


def previous_tag(tag: str) -> str | None:
    """The release tag before `tag`, if any."""
    tags = run("git", "tag", "--list", "v*", "--sort=-v:refname").split()
    older = tags[tags.index(tag) + 1 :] if tag in tags else []
    return older[0] if older else None


def changes(tag: str, prev: str | None) -> list[dict[str, str]]:
    """Each pull request (or, without one, commit) in the range, oldest first."""
    span = f"{prev}..{tag}" if prev else tag
    seen: dict[str, dict[str, str]] = {}
    for sha in run("git", "rev-list", "--reverse", "--first-parent", span).split():
        pulls = json.loads(run("gh", "api", f"repos/{REPO}/commits/{sha}/pulls"))
        if pulls:
            pr = pulls[0]
            seen.setdefault(
                pr["html_url"], {"title": pr["title"], "author": pr["user"]["login"], "url": pr["html_url"]}
            )
        else:
            commit = json.loads(run("gh", "api", f"repos/{REPO}/commits/{sha}"))
            author = (commit.get("author") or {}).get("login", "unknown")
            subject = commit["commit"]["message"].splitlines()[0]
            seen[sha] = {"title": subject, "author": author, "url": commit["html_url"]}
    return list(seen.values())


def new_contributors(entries: list[dict[str, str]]) -> list[dict[str, str]]:
    """Entries whose author, not the owner, has no merged pull request outside this release."""
    first: list[dict[str, str]] = []
    owner = REPO.split("/", maxsplit=1)[0]
    for author in dict.fromkeys(e["author"] for e in entries if e["author"] != owner):
        query = f"repo:{REPO} is:pr is:merged author:{author}"
        total = json.loads(run("gh", "api", "-X", "GET", "search/issues", "-f", f"q={query}"))["total_count"]
        mine = [e for e in entries if e["author"] == author and "/pull/" in e["url"]]
        if mine and total <= len(mine):
            first.append(mine[0])
    return first


def digests(directory: Path) -> str:
    """`sha256sum` lines for every file in the directory, sorted by name."""
    files = sorted(path for path in directory.iterdir() if path.is_file())
    return "".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in files)


def compose(
    tag: str, highlights: str, entries: list[dict[str, str]], newcomers: list[dict[str, str]], sums: str
) -> str:
    """The release notes, in the section order of AGENTS.md section 3."""
    prev = previous_tag(tag)
    lines = ["## Highlights ⭐️", "", highlights.strip(), "", "## What's Changed", ""]
    lines += [f"* {e['title']} by @{e['author']} in {e['url']}" for e in entries]
    if newcomers:
        lines += ["", "## New Contributors", ""]
        lines += [f"* @{e['author']} made their first contribution in {e['url']}" for e in newcomers]
    lines += ["", "## Checksums", "", "SHA-256 of every asset attached to this release:", "", "```text", sums.strip()]
    full = f"compare/{prev}...{tag}" if prev else f"commits/{tag}"
    lines += ["```", "", f"**Full Changelog**: https://github.com/{REPO}/{full}", ""]
    notes = "\n".join(lines)
    if "—" in notes:
        raise PreflightError("release notes contain an em dash")
    return notes


def highlights_of(tag: str, at: str) -> str:
    """The highlights written by hand for this release, without the licence above them."""
    text = run("git", "show", f"{at}:.github/releases/{tag}.md")
    return "\n".join(line for line in text.splitlines() if line.startswith("* "))


def preflight(args: argparse.Namespace) -> None:
    """Stop unless the tag may become a release."""
    check_tag(args.tag)
    check_versions(args.tag, args.tag)
    waiting = left_out(args.tag)
    if waiting:
        raise PreflightError(f"CHANGELOG.md at {args.tag} has {waiting} entries under Unreleased")
    if args.remote:
        check_remote()
    print(f"preflight: {args.tag} is ready to release")


def notes(args: argparse.Namespace) -> None:
    """Print the text of the release."""
    entries = changes(args.tag, previous_tag(args.tag))
    body = highlights_of(args.tag, args.tag)
    print(compose(args.tag, body, entries, new_contributors(entries), digests(args.assets)), end="")


def rehearse(args: argparse.Namespace) -> None:
    """Print the text of the release that the last commit would make, and what is still missing."""
    project = tomllib.loads(run("git", "show", "HEAD:pyproject.toml"))["project"]
    tag = f"v{project['version']}"
    check_versions(tag, "HEAD", r"\d{4}-\d{2}-\d{2}|Unreleased")
    text = compose(tag, highlights_of(tag, "HEAD"), [], [], digests(args.assets))
    print(text.replace("## What's Changed\n", "## What's Changed\n\nGitHub fills this in for a signed tag.\n"), end="")
    waiting = left_out("HEAD")
    if waiting:
        print(f"release: before the tag, {waiting} entries of CHANGELOG.md move from Unreleased to {tag[1:]}")
    if f"## [{tag[1:]}] - Unreleased\n" in run("git", "show", "HEAD:CHANGELOG.md"):
        print("release: before the tag, CHANGELOG.md gets the day of the release")
    print(f"release: a trial of {PROJECT} {tag[1:]}; nothing was signed or sent")


def steady(args: argparse.Namespace) -> None:
    """Give a CycloneDX list the time of the last commit and no random number."""
    parts = json.loads(args.file.read_text(encoding="utf-8"))
    parts.pop("serialNumber", None)
    parts["metadata"]["timestamp"] = run("git", "log", "-1", "--format=%cI").strip()
    args.file.write_text(json.dumps(parts, indent=2) + "\n", encoding="utf-8")


def parse(argv: list[str] | None) -> argparse.Namespace:
    """Read the words of the command."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    pre = sub.add_parser("preflight")
    pre.set_defaults(does=preflight)
    pre.add_argument("tag")
    pre.add_argument("--remote", action="store_true", help="also require zero open alerts and issues")
    text = sub.add_parser("notes")
    text.set_defaults(does=notes)
    text.add_argument("tag")
    trial = sub.add_parser("try")
    trial.set_defaults(does=rehearse)
    for command in (text, trial):
        command.add_argument("--assets", type=Path, required=True, help="the directory of release assets")
    fixed = sub.add_parser("steady")
    fixed.set_defaults(does=steady)
    fixed.add_argument("file", type=Path)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Do what was asked; report a blocking failure on stderr."""
    args = parse(argv)
    try:
        if "tag" in args:
            version_of(args.tag)  # before the tag reaches git
        args.does(args)
    except PreflightError as error:
        print(f"release: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
