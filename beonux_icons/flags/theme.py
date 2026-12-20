"""Write the flags into a freedesktop theme: ``scalable/intl/flag-<code>.svg``.

The Icon Naming Specification's International context (directory
``intl``) is where flags belong. Flags have no hand-tuned pixel sizes and
no ``-symbolic`` twin (a flag's colours are its meaning), so each is one
scalable file; a territory that flies its sovereign's flag, and the
``flag-uk`` spelling, are relative symlinks to the drawn flag.
"""

from __future__ import annotations

from pathlib import Path

from . import FLAGS, SAME_AS, svg

FOLDER = "scalable"
CONTEXT = "intl"
SIZE = 128
EXTRA_ALIASES = {"uk": "gb"}  # ISO 3166-1 exceptionally reserves UK for the United Kingdom


def name(code: str) -> str:
    """The icon name of the flag `code`."""
    return f"flag-{code}"


def aliases() -> dict[str, str]:
    """Every alias code and the drawn code it shows."""
    return {**SAME_AS, **EXTRA_ALIASES}


def install(root: Path) -> tuple[int, int]:
    """Write every flag under `root`; return (files, links)."""
    d = root / FOLDER / CONTEXT
    d.mkdir(parents=True, exist_ok=True)
    for code in sorted(FLAGS):
        (d / f"{name(code)}.svg").write_text(svg(code, SIZE), encoding="utf-8")
    for alias, code in sorted(aliases().items()):
        (d / f"{name(alias)}.svg").symlink_to(f"{name(code)}.svg")
    return len(FLAGS), len(aliases())
