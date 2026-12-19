#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Hold the locked third-party packages to dependency-baseline.json (AGENTS.md section 11.4).

The count may only go down: more packages than the baseline fails, and so does
fewer, until the baseline records the improvement.
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "beonux-icons"


def locked() -> list[str]:
    """Third-party package names in uv.lock."""
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    return sorted(p["name"] for p in lock["package"] if p["name"] != PROJECT)


def main() -> int:
    """Compare the lock with the baseline; print the result."""
    allowed = json.loads((ROOT / "dependency-baseline.json").read_text(encoding="utf-8"))["python"]
    count = len(locked())
    if count > allowed:
        print(f"dependencies: {count} locked packages, baseline {allowed}; a new one needs approval by name")
        return 1
    if count < allowed:
        print(f"dependencies: {count} locked packages, below baseline {allowed}; lower the baseline to {count}")
        return 1
    print(f"dependencies: {count} locked packages, at baseline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
