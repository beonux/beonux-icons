"""The beonux web icon family: every meaning in line, solid, duotone and flat.

``FAMILY`` lists the meanings by web name, batch by batch. A meaning
enters it only with all four styles drawn (docs/STYLES.md); the line
style is always the catalogue icon named by ``Meaning.source``.
"""

from __future__ import annotations

from .. import catalog
from ..glyphs.base import Glyph
from .batch01 import BATCH as BATCH01
from .batch02 import BATCH as BATCH02
from .batch03 import BATCH as BATCH03
from .batch04 import BATCH as BATCH04
from .batch05 import BATCH as BATCH05
from .model import Duotone, Fill, Meaning

BATCHES: tuple[tuple[Meaning, ...], ...] = (BATCH01, BATCH02, BATCH03, BATCH04, BATCH05)
FAMILY: dict[str, Meaning] = {m.name: m for batch in BATCHES for m in batch}

__all__ = ["BATCHES", "FAMILY", "Duotone", "Fill", "Meaning", "line_glyph"]


def line_glyph(meaning: Meaning, reg: catalog.Registry | None = None) -> Glyph:
    """The meaning's canonical line drawing: its catalogue icon's Symbol."""
    reg = reg or catalog.load()
    ctx, name = meaning.source.split("/", 1)
    return reg.entries[ctx][name].symbolic_glyph
