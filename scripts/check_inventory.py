#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Hold docs/DEPENDENCIES.md to what this repository really takes from others.

Each package that pyproject.toml asks for, each action of a workflow, each
program that npx or pipx fetches, and each container image needs a line in a
table there: its name in backquotes first, and the reason last. A line about
something that nothing uses any more is a fault too.

Standard library only.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = "docs/DEPENDENCIES.md"
NAME = re.compile(r"[A-Za-z0-9][\w.-]*")
# In a workflow, a Makefile or a Dockerfile: an action, a program for npx, one for pipx, an image.
TAKEN = (
    re.compile(r"^\s*(?:- )?uses:\s*([\w.-]+/[\w.-]+)", re.M),
    re.compile(r"^\w+\s*:=\s*([\w-]+)@[\d.]+$", re.M),
    re.compile(r"\bpipx install (?:-\S+ )*([\w.-]+)=="),
    re.compile(r"\bpipx inject \S+ ([\w.-]+)=="),
    re.compile(r"^FROM\s+([^\s@:]+)", re.M),
)
WORDS = 3  # fewer say no reason
PLACES = ("Makefile", ".github/workflows/", ".devcontainer/Dockerfile", ".clusterfuzzlite/Dockerfile")
ROW = re.compile(r"^\| `([^`]+)` \|(?:.*\|)? ([^|]+) \|$", re.M)


def packages_in(text: str) -> set[str]:
    """The packages that pyproject.toml asks for by name."""
    project = tomllib.loads(text)
    asked = [*project["project"].get("dependencies", ())]
    for group in project.get("dependency-groups", {}).values():
        asked += group
    return {NAME.match(line).group() for line in asked}


def used_by(files: dict[str, str]) -> set[str]:
    """Every name that these files take from others."""
    found = packages_in(files["pyproject.toml"])
    for name, text in files.items():
        if name.startswith(PLACES):
            found.update(*(kind.findall(text) for kind in TAKEN))
    return found


def faults_in(page: str, used: set[str]) -> list[str]:
    """What the page leaves out, and what it names for nothing."""
    told = dict(ROW.findall(page))
    faults = [f"{name} has no line in {PAGE}" for name in sorted(used - set(told))]
    faults += [f"{name} is in {PAGE}, and nothing uses it" for name in sorted(set(told) - used)]
    return faults + [f"{name} has no reason" for name, why in sorted(told.items()) if len(why.split()) < WORDS]


def main() -> int:
    """Compare the page with the files that Git knows."""
    command = ["git", "ls-files", "-z", "pyproject.toml", *PLACES]
    listed = subprocess.check_output(command, cwd=ROOT, text=True)  # noqa: S603 - fixed words
    files = {name: (ROOT / name).read_text(encoding="utf-8") for name in listed.split("\0") if name}
    used = used_by(files)
    faults = faults_in((ROOT / PAGE).read_text(encoding="utf-8"), used)
    print("\n".join(faults) or f"inventory: {len(used)} things from others, each with its reason")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
