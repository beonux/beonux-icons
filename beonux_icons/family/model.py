"""The web icon family's data model: one meaning, four hand-drawn styles.

A meaning has one canonical line drawing, the catalogue Glyph (AGENTS.md
rule 7). Its solid, duotone and flat siblings are drawn by hand on the
same 24-unit grid, on the line drawing's silhouette and metaphor (owner
decision 2026-12-20, ADR 0007, docs/STYLES.md):

* ``Fill`` (solid and flat): closed ``body`` shapes and open ``soft``
  strokes, ``detail`` shapes and open ``line`` strokes drawn over them,
  and knock-outs: ``cut`` strokes and ``hole`` shapes, subtracted from
  every part so they read as gaps. Strokes are 2 grid units wide. Solid
  inks all of it in ``currentColor``; flat inks ``body`` and ``soft`` in
  the hue's top stop and ``detail`` and ``line`` in its deep stop.
* ``Duotone``: the line drawing itself plus ``tone``, closed shapes
  filled in ``currentColor`` at the tone opacity, under the strokes.

Each may carry a ``small`` sibling for 16 px, like a Glyph's ``small=``.
"""

from __future__ import annotations

from dataclasses import dataclass, field


def _tup(value: str | tuple[str, ...] | list[str]) -> tuple[str, ...]:
    return (value,) if isinstance(value, str) else tuple(value)


@dataclass(frozen=True)
class Fill:
    """A solid or flat drawing: filled shapes, strokes and knock-outs."""

    body: tuple[str, ...] = ()
    soft: tuple[str, ...] = ()
    detail: tuple[str, ...] = ()
    line: tuple[str, ...] = ()
    cut: tuple[str, ...] = ()
    hole: tuple[str, ...] = ()
    small: Fill | None = field(default=None, compare=False)

    def parts(self) -> int:
        """Sub-paths drawn, knock-outs included (empty means not drawn)."""
        return sum(d.count("M") for d in self.paths())

    def paths(self) -> tuple[str, ...]:
        """Every path of the drawing, in field order."""
        return self.body + self.soft + self.detail + self.line + self.cut + self.hole


def fill(body=(), soft=(), detail=(), line=(), cut=(), hole=(), small=None) -> Fill:  # noqa: PLR0913, PLR0917 - one per part
    """Build a Fill; single strings are accepted for each part."""
    return Fill(_tup(body), _tup(soft), _tup(detail), _tup(line), _tup(cut), _tup(hole), small)


@dataclass(frozen=True)
class Duotone:
    """The line drawing's secondary tone: closed shapes under its strokes."""

    tone: tuple[str, ...] = ()
    small: Duotone | None = field(default=None, compare=False)


def duo(tone=(), small=None) -> Duotone:
    """Build a Duotone; a single string is accepted."""
    return Duotone(_tup(tone), small)


@dataclass(frozen=True)
class Meaning:
    """One meaning of the web family, in every style.

    name      web name: kebab-case, base noun first (``search-check``).
    title     the accessible name.
    category  the web catalogue category (docs/STYLES.md).
    source    the catalogue icon (``context/name``) whose ``-symbolic``
              drawing is the line style.
    hue       the flat style's hue family (``palette.HUE``).
    aliases   further web names (Lucide-style), never second drawings.
    """

    name: str
    title: str
    category: str
    source: str
    hue: str
    solid: Fill
    duotone: Duotone
    flat: Fill
    aliases: tuple[str, ...] = ()
    since: str = "0.0.3"
