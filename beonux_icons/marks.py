"""Theme marks: the logo of each static-site theme, one beonux glyph each.

A mark is a beonux original (Design Guidelines 0.0.4, Icons, "Third-party
icons", tier A, p. 37): a glyph on the 24-unit grid and a hue family. Where
beonux already draws the meaning, the mark points at that glyph, never a
copy (AGENTS.md rule 7); the rest are drawn in ``glyphs.marks_ssg``.

Marks are not part of the freedesktop themes: a website is not an app on
the computer. ``beonux_icons.web`` exports them as the web subset that is
published to cloudcdn.pro (AGENTS.md rule 6). Their names live in their own
``ssg-`` namespace, so they never collide with an icon theme name.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import palette
from .glyphs import core
from .glyphs import marks_ssg as N
from .glyphs import mimetypes_media as MM
from .glyphs.base import Glyph

PREFIX = "ssg-"


@dataclass(frozen=True)
class Mark:
    """One theme's logo.

    keyword   the theme's name and URL, one lower-case word.
    glyph     the drawing, on the 24-unit grid.
    hue       a hue family (palette.HUE): the colour of the favicon and icon.
    title     the accessible name.
    meaning   what the drawing shows, for the docs and the review sheet.
    reuses    the beonux icon whose glyph this is, or "" for a new drawing.
    """

    keyword: str
    glyph: Glyph
    hue: str
    title: str
    meaning: str
    reuses: str = ""

    @property
    def name(self) -> str:
        """The namespaced name: ``ssg-<keyword>``."""
        return f"{PREFIX}{self.keyword}"


# Accessible names that are not the keyword capitalised.
TITLES = {"ai": "AI", "cli": "CLI", "ide": "IDE", "saas": "SaaS"}

# Hue families only the marks use, as (top, bottom) like palette.CERAMIC.
# Security is red and portfolio antique gold (owner decisions, 2026-12-20);
# neither is a Ceramic tile hue, so they live here and not in the palette
# (docs/DESIGN-DELTA.md).
WEB_HUES = {
    "red": ("#E23B4E", "#A81F33"),
    "gold": ("#C89721", "#946A0C"),
}


def hue_stops(hue: str) -> tuple[str, str]:
    """(top, bottom) of a mark's hue: a web-only family or a Ceramic one."""
    if hue in WEB_HUES:
        return WEB_HUES[hue]
    top, bottom, _ = palette.ceramic(hue)
    return top, bottom


def _m(keyword: str, glyph: Glyph, hue: str, meaning: str, reuses: str = "") -> Mark:
    return Mark(keyword, glyph, hue, TITLES.get(keyword, keyword.capitalize()), meaning, reuses)


# Order: the themes gallery's order (alphabetical). Neighbours never share a
# hue. Hues follow the Hue table of docs/GLYPH-BRIEF.md where it has a row;
# money, sport and the web-only families are set out in docs/THEME-MARKS.md.
SSG: dict[str, Mark] = {
    m.keyword: m
    for m in (
        _m("academic", N.ACADEMIC, "lime", "a mortarboard over an open book"),
        _m("accounting", N.ACCOUNTING, "green", "a column of figures with a double-ruled total"),
        _m("advisor", N.ADVISOR, "neutral-dark", "a signpost pointing two ways"),
        _m("ai", N.AI, "violet", "a processor die with a sparkle"),
        _m("app", N.APP, "coral", "a phone with a grid of apps"),
        _m("audio", MM.AUDIO, "purple", "a sound waveform", "mimetypes/audio-x-generic"),
        _m("banking", N.BANKING, "blue", "a bank: pediment, four columns, two steps"),
        _m("blog", N.BLOG, "magenta", "a quill over the line it writes"),
        _m("cli", N.CLI, "teal", "a terminal window with a prompt and a cursor"),
        _m("club", N.CLUB, "coral", "a club roundel with a star"),
        _m("consulting", N.CONSULTING, "blue", "an expert with a speech bubble"),
        _m("dashboard", N.DASHBOARD, "neutral-dark", "a console of panels: sidebar, trend and bars"),
        _m("data", N.DATA, "teal", "a scatter of points on axes"),
        _m("docs", N.DOCS, "blue", "an open manual with a search lens"),
        _m("ecommerce", N.ECOMMERCE, "coral", "a shopfront with an awning"),
        _m("font", N.FONT, "magenta", "an em square with its guides and a text cursor"),
        _m("generator", N.GENERATOR, "amber", "a stack of pages struck by a bolt"),
        _m("ide", N.IDE, "violet", "an editor window with a gutter and indented code"),
        _m("investment", N.INVESTMENT, "green", "three rising candlesticks"),
        _m("opensource", N.OPENSOURCE, "violet", "code brackets round a heart"),
        _m("payments", N.PAYMENTS, "amber", "a card with contactless waves"),
        _m("planner", N.PLANNER, "blue", "a calendar with a day ticked off"),
        _m("platform", N.PLATFORM, "neutral-mid", "a hub with four services plugged in"),
        _m("portfolio", N.PORTFOLIO, "gold", "a gallery wall with a starred frame"),
        _m("product", N.PRODUCT, "coral", "a rocket at launch"),
        _m("research", N.RESEARCH, "lime", "a microscope"),
        _m("saas", N.SAAS, "teal", "a cloud with a renewal loop"),
        _m("science", N.SCIENCE, "lime", "an atom"),
        _m("security", core.SECURITY, "red", "a shield and a check", "apps/beonux-security"),
        _m("specification", N.SPECIFICATION, "violet", "a sheet with its dimension lines"),
    )
}
