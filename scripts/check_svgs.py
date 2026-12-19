#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Every built icon is inert: no script, no event handler, no external reference, no bitmap.

Usage: python scripts/check_svgs.py <themes-dir>

SECURITY.md promises this of every SVG the build writes. Links inside one
file (href="#id") are allowed; anything else that would make a renderer run
code or fetch a resource fails.

The file is parsed, not searched, so a prefixed <s:script>, an entity that
expands to markup, an animation that rewrites href, a style sheet and a
processing instruction that loads one are all seen. The parse stops at a
document type declaration, so no entity is ever expanded.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from xml.parsers import expat

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
ELEMENTS = {
    "script": "script",
    "foreignObject": "embedded document",
    "iframe": "embedded document",
    "object": "embedded document",
    "embed": "embedded document",
    "image": "bitmap",
    "style": "style sheet",
    "set": "animation",
    "animate": "animation",
    "animateMotion": "animation",
    "animateTransform": "animation",
}
EXTERNAL_URL = re.compile(r"url\(\s*['\"]?(?!#)", re.IGNORECASE)


class _Doctype(Exception):
    """Raised to stop the parse at a document type declaration."""


class _Scan:
    """Collects the names of the forbidden constructs, each once, in order."""

    def __init__(self) -> None:
        self.found: list[str] = []

    def flag(self, name: str) -> None:
        if name not in self.found:
            self.found.append(name)

    def doctype(self, *_: object) -> None:
        self.flag("document type declaration")
        raise _Doctype

    def instruction(self, *_: object) -> None:
        self.flag("processing instruction")  # <?xml-stylesheet?> fetches a style sheet

    def element(self, name: str, attrs: dict[str, str]) -> None:
        ns, _, local = name.rpartition(" ")
        if ns != SVG_NS:
            self.flag("foreign element")
        if local in ELEMENTS:
            self.flag(ELEMENTS[local])
        for key, value in attrs.items():
            self.attribute(key, value)

    def attribute(self, key: str, value: str) -> None:
        ns, _, local = key.rpartition(" ")
        if ns not in ("", XLINK_NS):
            self.flag("foreign attribute")
        if local.lower().startswith("on"):
            self.flag("event handler")
        if local == "href" and not value.startswith("#"):
            self.flag("external reference")
        if EXTERNAL_URL.search(value):
            self.flag("external url()")


def problems(svg: str) -> list[str]:
    """The names of the forbidden constructs found in one SVG."""
    scan = _Scan()
    parser = expat.ParserCreate(namespace_separator=" ")
    parser.StartDoctypeDeclHandler = scan.doctype
    parser.StartElementHandler = scan.element
    parser.ProcessingInstructionHandler = scan.instruction
    try:
        parser.Parse(svg, True)
    except _Doctype:
        pass
    except expat.ExpatError:
        scan.flag("not well-formed XML")
    return scan.found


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
