#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Every built icon is inert: no script, no event handler, no external reference, no bitmap.

Usage: python scripts/check_svgs.py <themes-dir>

SECURITY.md promises this of every SVG the build writes. Links inside one
file (href="#id") are allowed; anything else that would make a renderer run
code or fetch a resource fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FORBIDDEN = {
    "script": re.compile(r"<script\b", re.IGNORECASE),
    "event handler": re.compile(r"\son[a-z]+\s*=", re.IGNORECASE),
    "embedded document": re.compile(r"<(foreignObject|iframe|object|embed)\b", re.IGNORECASE),
    "bitmap": re.compile(r"<image\b", re.IGNORECASE),
    "external reference": re.compile(r"""(?:xlink:)?href\s*=\s*["'](?!#)""", re.IGNORECASE),
    "external url()": re.compile(r"url\(\s*['\"]?(?!#)", re.IGNORECASE),
}


def problems(svg: str) -> list[str]:
    """The names of the forbidden constructs found in one SVG."""
    return [name for name, pattern in FORBIDDEN.items() if pattern.search(svg)]


def main() -> int:
    """Scan every regular SVG file under the directory given; print each offender."""
    root = Path(sys.argv[1])
    files = [p for p in root.rglob("*.svg") if not p.is_symlink()]
    bad = {p: found for p in files if (found := problems(p.read_text(encoding="utf-8")))}
    for path, found in sorted(bad.items()):
        print(f"{path}: {', '.join(found)}")
    print(f"svgs: {len(files)} files, {len(bad)} with forbidden content")
    return 1 if bad or not files else 0


if __name__ == "__main__":
    sys.exit(main())
