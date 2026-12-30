"""Export the flags for the web: ``<out>/<code>.svg`` and ``<out>/index.json``.

Usage: python3 -m beonux_icons.flags.web [--out build/web/flags]

One file per code, so a language selector can ask for ``flags/<code>.svg``
without a lookup; a territory that flies its sovereign's flag gets that
drawing under its own name and title, and ``index.json`` says so
(``same_as``). Each file is the theme's drawing at 24 px on the 24-unit
grid. Only SVG is written (AGENTS.md rule 4).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import FLAGS, SAME_AS, svg
from .names import COUNTRIES, NAMES

SIZE = 24


def entry(code: str) -> dict[str, str]:
    """The index entry for one code."""
    item = {"code": code, "name": NAMES[code], "file": f"{code}.svg"}
    item["kind"] = "country" if code in COUNTRIES else "other"
    if code in SAME_AS:
        item["same_as"] = SAME_AS[code]
    return item


def export(out: Path) -> int:
    """Write every flag and the index under `out`; return the number of SVG files."""
    out.mkdir(parents=True, exist_ok=True)
    codes = sorted(NAMES)
    for code in codes:
        (out / f"{code}.svg").write_text(svg(code, SIZE), encoding="utf-8")
    index = [entry(code) for code in codes]
    (out / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(codes)


def main() -> None:
    """Export the flags."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="build/web/flags")
    args = ap.parse_args()
    count = export(Path(args.out))
    print(f"flags: {len(FLAGS)} drawn, {count} SVG files")


if __name__ == "__main__":
    main()
