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

from .glyphs import apps_system as S
from .glyphs import apps_tools as T
from .glyphs import categories as C
from .glyphs import core
from .glyphs import devices as D
from .glyphs import marks_ssg as N
from .glyphs import mimetypes as M
from .glyphs import symbols_web as W
from .glyphs.base import Glyph

PREFIX = "ssg-"


@dataclass(frozen=True)
class Mark:
    """One theme's logo.

    keyword   the theme's name and URL, one lower-case word.
    glyph     the drawing, on the 24-unit grid.
    hue       a hue family (palette.HUE): the identity of the favicon tile.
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
TITLES = {"ai": "AI", "api": "API", "cli": "CLI", "ide": "IDE", "saas": "SaaS"}


def _m(keyword: str, glyph: Glyph, hue: str, meaning: str, reuses: str = "") -> Mark:
    return Mark(keyword, glyph, hue, TITLES.get(keyword, keyword.capitalize()), meaning, reuses)


# Order: the themes gallery's order. Hues follow the Hue table of
# docs/GLYPH-BRIEF.md; money and sport have no row there (see the docs).
SSG: dict[str, Mark] = {
    m.keyword: m
    for m in (
        _m("manual", T.BOOK_OPEN, "blue", "an open book", "apps/gnome-books"),
        _m("cli", core.TERMINAL, "neutral-dark", "a prompt", "apps/kitty"),
        _m("library", N.LIBRARY, "blue", "books on a shelf, one leaning"),
        _m("cryptography", T.KEY, "green", "a key", "apps/gnupg"),
        _m("science", C.SCIENCE, "lime", "a flask", "categories/applications-science"),
        _m("opensource", T.GIT, "violet", "a branch that forks and joins", "apps/gitg"),
        _m("ide", core.EDITOR, "violet", "angle brackets with a bar", "apps/helix"),
        _m("app", core.APPS, "coral", "a 2 x 2 grid of apps", "apps/beonux-apps"),
        _m("security", core.SECURITY, "green", "a shield and a check", "apps/beonux-security"),
        _m("platform", N.PLATFORM, "neutral-mid", "three modules stacked on a base"),
        _m("api", S.PLUG, "teal", "a plug", "apps/extensions"),
        _m("ai", N.AI, "violet", "two sparkles"),
        _m("docs", T.DEV_BOOK, "blue", "a book with code brackets", "apps/devhelp"),
        _m("specification", N.SPECIFICATION, "violet", "a sheet with a set-square"),
        _m("generator", N.GENERATOR, "amber", "a bolt"),
        _m("saas", W.CLOUD, "teal", "a cloud", "actions/cloud"),
        _m("fintech", N.FINTECH, "teal", "a wallet"),
        _m("payments", W.PAYMENT_CARD, "amber", "a card", "actions/payment-card"),
        _m("banking", N.BANKING, "green", "a bank: pediment and columns"),
        _m("accounting", T.CALCULATOR, "lime", "a calculator", "apps/accessories-calculator"),
        _m("data", M.DATABASE, "teal", "a database cylinder", "mimetypes/x-office-database"),
        _m("dashboard", M.CHART, "neutral-dark", "a bar chart", "mimetypes/x-office-chart"),
        _m("audio", D.AUDIO_HEADPHONES, "purple", "headphones", "devices/audio-headphones"),
        _m("consulting", W.CHAT, "blue", "two speech bubbles", "actions/chat"),
        _m("investment", N.INVESTMENT, "amber", "a rising line with an arrow"),
        _m("advisor", N.ADVISOR, "neutral-dark", "a compass"),
        _m("agency", C.OFFICE, "magenta", "a briefcase", "categories/applications-office"),
        _m("portfolio", T.PHOTO_STACK, "magenta", "a stack of pictures", "apps/gnome-photos"),
        _m("academic", C.EDUCATION, "lime", "a mortarboard", "categories/applications-education"),
        _m("research", N.RESEARCH, "lime", "a lens over a rising line"),
        _m("blog", N.BLOG, "magenta", "a pencil writing a line"),
        _m("font", T.FONT, "magenta", "a type cursor", "apps/font-viewer"),
        _m("planner", T.CALENDAR, "amber", "a calendar", "apps/calendar"),
        _m("gym", N.GYM, "green", "a dumbbell"),
        _m("cycling", N.CYCLING, "green", "a bicycle"),
        _m("product", S.PACKAGE, "coral", "a box", "apps/system-software-package-manager"),
        _m("ecommerce", T.STORE_BAG, "coral", "a shopping bag", "apps/system-software-install"),
    )
}
