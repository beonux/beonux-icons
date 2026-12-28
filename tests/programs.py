"""Help for the tests that start this repository's programs, as `make` does.

An outside program (rsvg-convert, magick, gh) is replaced by a stand-in: a
small shell script in a folder put first on PATH. It writes down how it was
called, so a test can check that, and needs nothing installed.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTE = """printf '%s\\n' "$*" >> "${0%/*}/log"\n"""
#: rsvg-convert: copy the SVG to the file after -o, so a test sees what was to be drawn.
CONVERTER = (
    NOTE
    + """while [ $# -gt 0 ]; do
  case "$1" in -o) out=$2; shift ;; *.svg) from=$1 ;; esac
  shift
done
cp "$from" "$out"
"""
)
#: magick: write a word into the file named last.
MAGICK = NOTE + """for out; do :; done\necho joined > "$out"\n"""


def stand_in(folder: Path, name: str, body: str = CONVERTER) -> Path:
    """Write the stand-in program `name` under `folder`; return its path."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(f"#!/bin/sh\n{body}", encoding="utf-8")
    path.chmod(0o755)
    return path


def calls(folder: Path) -> list[str]:
    """How the stand-ins in `folder` were called, one line for each call."""
    log = folder / "log"
    return log.read_text(encoding="utf-8").splitlines() if log.exists() else []


def run(*argv: object, tools: Path | None = None, cwd: Path = ROOT) -> subprocess.CompletedProcess[str]:
    """Run Python with `argv`, the stand-ins in `tools` first on PATH; return how it ended."""
    path = os.pathsep.join(filter(None, (str(tools) if tools else "", os.environ["PATH"])))
    return subprocess.run(  # noqa: S603 - this repository's own programs
        [sys.executable, *map(str, argv)],
        cwd=cwd,
        env={**os.environ, "PATH": path},
        capture_output=True,
        text=True,
        check=False,
    )
