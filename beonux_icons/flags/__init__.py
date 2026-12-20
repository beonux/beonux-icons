"""World flags in the round beonux flag (docs/FLAGS.md, docs/adr/0006-world-flags.md).

``FLAGS`` maps a code to the function drawing its field; ``SAME_AS`` maps
a territory whose only flag in law is its sovereign's to that code (one
drawing per meaning: an alias, never a second drawing).
"""

from __future__ import annotations

from collections.abc import Callable

from . import table_ac, table_di, table_jm, table_ns, table_tz
from .draw import Parts
from .names import NAMES
from .shape import render

FLAGS: dict[str, Callable[[], Parts]] = {
    **table_ac.FLAGS,
    **table_di.FLAGS,
    **table_jm.FLAGS,
    **table_ns.FLAGS,
    **table_tz.FLAGS,
}

SAME_AS = {
    "bl": "fr",
    "bq": "nl",
    "bv": "no",
    "gf": "fr",
    "gp": "fr",
    "hm": "au",
    "mf": "fr",
    "mq": "fr",
    "nc": "fr",
    "pm": "fr",
    "re": "fr",
    "sj": "no",
    "um": "us",
    "wf": "fr",
    "yt": "fr",
}


def drawn(code: str) -> str:
    """The code whose drawing `code` shows."""
    return SAME_AS.get(code, code)


def title(code: str) -> str:
    """The flag's accessible title."""
    return f"{NAMES[code]} flag"


def svg(code: str, size: int = 24) -> str:
    """The flag `code` as SVG text."""
    return render(code, title(code), FLAGS[drawn(code)](), size)
