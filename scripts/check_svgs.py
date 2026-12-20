#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Every built icon is inert: no script, no event handler, no external reference, no bitmap.

Usage: python scripts/check_svgs.py [--web] <dir>

SECURITY.md promises this of every SVG the build writes. Links inside one
file (href="#id") are allowed; anything else that would make a renderer run
code or fetch a resource fails.

The file is parsed, not searched, so a prefixed <s:script>, an entity that
expands to markup, an animation that rewrites href, a style sheet and a
processing instruction that loads one are all seen. The parse stops at a
document type declaration, so no entity is ever expanded.

`--web` (the theme marks' web subset, `make web-check`) allows one style
sheet: a `<style>` whose whole text is the colour-scheme rule
`beonux_icons/web.py` writes, two hex colours and nothing else, so it can
neither import nor fetch. The icon themes never allow one.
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
SCHEME_RULE = re.compile(
    r"svg\{color:#[0-9A-Fa-f]{6}\}"
    r"@media \(prefers-color-scheme:dark\)\{svg\{color:#[0-9A-Fa-f]{6}\}\}"
)
EXTERNAL_URL = re.compile(r"url\(\s*['\"]?(?!#)", re.IGNORECASE)


class _Doctype(Exception):
    """Raised to stop the parse at a document type declaration."""


class _Scan:
    """Collects the names of the forbidden constructs, each once, in order."""

    def __init__(self, scheme: bool = False) -> None:
        self.found: list[str] = []
        self.scheme = scheme  # allow the one colour-scheme style sheet
        self.style: list[str] | None = None  # text of the open <style>, when allowed

    def text(self, data: str) -> None:
        """Function `text`."""
        if self.style is not None:
            self.style.append(data)

    def end(self, name: str) -> None:
        """Function `end`."""
        if self.style is not None and name == f"{SVG_NS} style":
            if not SCHEME_RULE.fullmatch("".join(self.style)):
                self.flag("style sheet")
            self.style = None

    def flag(self, name: str) -> None:
        """Function `flag`."""
        if name not in self.found:
            self.found.append(name)

    def doctype(self, *_: object) -> None:
        """Function `doctype`."""
        self.flag("document type declaration")
        raise _Doctype

    def instruction(self, *_: object) -> None:
        """Function `instruction`."""
        self.flag("processing instruction")  # <?xml-stylesheet?> fetches a style sheet

    def element(self, name: str, attrs: dict[str, str]) -> None:
        """Function `element`."""
        ns, _, local = name.rpartition(" ")
        if ns != SVG_NS:
            self.flag("foreign element")
        if local == "style" and self.scheme and ns == SVG_NS and self.style is None:
            self.style = []
        elif local in ELEMENTS:
            self.flag(ELEMENTS[local])
        for key, value in attrs.items():
            self.attribute(key, value)

    def attribute(self, key: str, value: str) -> None:
        """Function `attribute`."""
        ns, _, local = key.rpartition(" ")
        if ns not in ("", XLINK_NS):
            self.flag("foreign attribute")
        if local.lower().startswith("on"):
            self.flag("event handler")
        if local == "href" and not value.startswith("#"):
            self.flag("external reference")
        if EXTERNAL_URL.search(value):
            self.flag("external url()")


def problems(svg: str, scheme: bool = False) -> list[str]:
    """The names of the forbidden constructs found in one SVG; `scheme` allows
    the colour-scheme style sheet of the web subset."""
    scan = _Scan(scheme)
    parser = expat.ParserCreate(namespace_separator=" ")
    parser.StartDoctypeDeclHandler = scan.doctype
    parser.StartElementHandler = scan.element
    parser.EndElementHandler = scan.end
    parser.CharacterDataHandler = scan.text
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
    args = sys.argv[1:]
    scheme = args[:1] == ["--web"]
    root = Path(args[-1])
    files = [p for p in root.rglob("*.svg") if not p.is_symlink()]
    bad = {p: found for p in files if (found := problems(p.read_text(encoding="utf-8"), scheme))}
    for path, found in sorted(bad.items()):
        print(f"{path}: {', '.join(found)}")
    print(f"svgs: {len(files)} files, {len(bad)} with forbidden content")
    return 1 if bad or not files else 0


if __name__ == "__main__":
    sys.exit(main())
