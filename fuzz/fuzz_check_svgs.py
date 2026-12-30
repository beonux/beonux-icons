#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
"""Fuzz target for scripts/check_svgs.py, the inert-SVG check.

check(data) is the property: problems() never raises on any input, and an
SVG it accepts holds no script, event handler, embedded document, bitmap,
style sheet, animation, processing instruction, foreign element or
external reference, read by a second walk written separately here.
ClusterFuzzLite runs it under Atheris on pull requests (.clusterfuzzlite/);
make check replays the seed corpus in fuzz/corpus/check_svgs/ through
check() without Atheris.
"""

from __future__ import annotations

import sys
from pathlib import Path
from xml.parsers import expat

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_svgs

try:
    import atheris  # fuzz-only: the ClusterFuzzLite image provides it
except ImportError:
    atheris = None

SVG = "http://www.w3.org/2000/svg"
ACTIVE = ("script", "foreignObject", "iframe", "object", "embed", "image", "style", "set", "animate")


class NotInert(Exception):
    """The checker accepted an SVG that can run code or fetch a resource."""


def _require(ok: bool, what: str) -> None:
    if not ok:
        raise NotInert(what)


def _element(name: str, attrs: dict[str, str]) -> None:
    ns, _, local = name.rpartition("|")
    _require(ns == SVG, f"element outside SVG: {name}")
    _require(not local.startswith(ACTIVE), f"active element: {local}")
    for key, value in attrs.items():
        attr = key.rpartition("|")[2]
        _require(not attr.lower().startswith("on"), f"event handler: {key}")
        _require(attr != "href" or value.startswith("#"), f"external href: {value}")


def _instruction(target: str, _data: str) -> None:
    _require(False, f"processing instruction: {target}")


def _accepted_is_inert(svg: str) -> None:
    parser = expat.ParserCreate(namespace_separator="|")
    parser.StartElementHandler = _element
    parser.ProcessingInstructionHandler = _instruction
    parser.Parse(svg, True)


def check(data: bytes) -> None:
    """Raise if the checker crashes, or accepts an SVG that is not inert."""
    svg = data.decode("utf-8", errors="replace")
    if not check_svgs.problems(svg):
        _accepted_is_inert(svg)


def main() -> None:
    """Fuzz check() with Atheris."""
    if atheris is None:
        raise SystemExit("Atheris is not installed: ClusterFuzzLite runs this target")
    atheris.Setup(sys.argv, check)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
