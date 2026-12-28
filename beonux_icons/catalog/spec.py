"""The catalogue contract: which icon names exist and how each is drawn."""

from __future__ import annotations

from dataclasses import dataclass

from ..glyphs.base import Glyph

KINDS = ("ceramic", "badge", "device", "emblem", "folder", "document", "symbol", "status")
CONTEXTS = (
    "actions",
    "animations",
    "apps",
    "categories",
    "devices",
    "emblems",
    "emotes",
    "mimetypes",
    "places",
    "status",
)


@dataclass(frozen=True)
class Icon:
    """One icon design.

    kind      ceramic (squircle tile: only things you launch), badge
              (Settings pane: Symbol on a flat hue squircle), device
              (plate-less glazed object), emblem (filled circle, white rim:
              `hue` holds a hue family or a status token), folder,
              document (mimetype sheet),
              symbol (only `-symbolic` output), status (full-colour Symbol
              inked in a status token, plus `-symbolic`).
    hue       hue family for ceramic and document (palette.HUE keys).
    token     for status: status-ok, status-warn, status-critical,
              text-primary or accent.
    native    folder emboss drawn at folder scale (the shipped seven).
    open_     folder drawn open.
    symbolic  also emit `<name>-symbolic` (ignored for kind=symbol).
    rtl       also emit a mirrored `<name>-rtl` (and `-symbolic-rtl`).
    edged     one file for light and dark wherever the icon is its Symbol in
              full colour (`render.edged`): for the names a running program
              keeps when the theme changes.
    sym       optional full-size drawing for the `-symbolic` twin (folders,
              whose emboss is drawn at folder scale or is empty).
    """

    kind: str
    glyph: Glyph
    title: str
    hue: str | None = None
    token: str | None = None
    native: bool = False
    open_: bool = False
    symbolic: bool = True
    rtl: bool = False
    edged: bool = False
    sym: Glyph | None = None

    @property
    def symbolic_glyph(self) -> Glyph:
        """The drawing used for `-symbolic` output."""
        return self.sym if self.sym is not None else self.glyph


def ceramic(glyph: Glyph, hue: str, title: str, **kw) -> Icon:
    return Icon("ceramic", glyph, title, hue=hue, **kw)


def folder(glyph: Glyph, title: str, **kw) -> Icon:
    return Icon("folder", glyph, title, **kw)


def document(glyph: Glyph, hue: str, title: str, **kw) -> Icon:
    return Icon("document", glyph, title, hue=hue, **kw)


def symbol(glyph: Glyph, title: str, **kw) -> Icon:
    return Icon("symbol", glyph, title, **kw)


def status(glyph: Glyph, token: str, title: str, **kw) -> Icon:
    return Icon("status", glyph, title, token=token, **kw)


def badge(glyph: Glyph, hue: str, title: str, **kw) -> Icon:
    return Icon("badge", glyph, title, hue=hue, **kw)


def device(glyph: Glyph, title: str, **kw) -> Icon:
    return Icon("device", glyph, title, **kw)


def emblem(glyph: Glyph, colour: str, title: str, **kw) -> Icon:
    return Icon("emblem", glyph, title, hue=colour, **kw)
