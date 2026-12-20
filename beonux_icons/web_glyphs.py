"""The web glyphs: the Symbols a website uses, from the catalogue's drawings.

Each web name points at one catalogue icon (``context/name``) and is
exported as that icon's ``-symbolic`` drawing in ``currentColor``, so a
site's glyph and the desktop's are one drawing (AGENTS.md rule 7): there
is no web-only artwork. ``beonux_icons.web`` writes them to
``<out>/glyphs/`` for cloudcdn.pro (AGENTS.md rule 6).

``<name>.svg`` is the full drawing at 24 px, stroked 1.5 grid units, so
it keeps its detail at 24 px and above; ``16/<name>.svg`` is the 16 px
file, the hand-tuned ``small=`` drawing where a glyph has one, stroked
1.25 px, for 20 px and below (Design Guidelines 0.0.4, Icons, "Sizes"
and "Symbols", p. 35 and 37). Social and platform
marks are never here: sites use their owners' assets, unmodified.
"""

from __future__ import annotations

import json
from pathlib import Path

from . import catalog
from .catalog.spec import Icon
from .family import FAMILY
from .family.render import line

FOLDER = "glyphs"
SIZE = 24
SMALL = 16  # px: the hand-tuned drawing, in <FOLDER>/16/

# web name: catalogue icon. Grouped as docs/WEB-GLYPHS.md lists them.
GLYPHS: dict[str, str] = {
    # navigation and controls
    "menu": "actions/open-menu",
    "search": "status/search",
    "close": "actions/window-close",
    "arrow-up": "actions/go-up",
    "arrow-down": "actions/go-down",
    "arrow-left": "actions/go-previous",
    "arrow-right": "actions/go-next",
    "chevron-up": "actions/pan-up",
    "chevron-down": "actions/pan-down",
    "chevron-left": "actions/pan-start",
    "chevron-right": "actions/pan-end",
    "external-link": "actions/external-link",
    "checkbox": "actions/checkbox",
    "checkbox-checked": "actions/checkbox-checked",
    "checkbox-mixed": "actions/checkbox-mixed",
    "radio": "actions/radio",
    "radio-checked": "actions/radio-checked",
    "radio-mixed": "actions/radio-mixed",
    "theme": "status/appearance",
    "light-mode": "status/weather-clear",
    "dark-mode": "status/weather-clear-night",
    "language": "actions/language",
    # actions
    "copy": "actions/edit-copy",
    "share": "actions/share",
    "send-to": "actions/document-send",
    "download": "actions/document-save",
    "upload": "actions/upload",
    "export": "actions/document-export",
    "import": "actions/document-import",
    "heart": "actions/heart",
    "star": "status/starred",
    "flag": "actions/flag",
    "completed": "status/process-completed",
    # people, contact and time
    "user": "apps/preferences-desktop-user",
    "mail": "apps/internet-mail",
    "chat": "actions/chat",
    "rss": "mimetypes/internet-feed",
    "calendar": "apps/calendar",
    "clock": "apps/clock",
    "map-marker": "actions/mark-location",
    # security
    "lock": "status/lock",
    "key": "apps/gnupg",
    # commerce and data
    "cart": "actions/cart",
    "payment-card": "actions/payment-card",
    "chart-bar": "actions/chart-bar",
    "chart-line": "actions/chart-line",
    "cloud": "actions/cloud",
    # development
    "code": "actions/code",
    "terminal": "apps/kitty",
    "agent": "status/agent",
    "branch": "actions/branch",
    "commit": "actions/commit",
    "merge": "actions/merge",
    "pull-request": "actions/pull-request",
    "fork": "actions/fork",
}


# Accessible names that are not the web name in sentence case.
TITLES = {"rss": "Feed", "chart-bar": "Bar chart", "chart-line": "Line chart", "map-marker": "Location"}


def title(name: str) -> str:
    """A web glyph's accessible name: what it means on a page, not the source icon's name."""
    return TITLES.get(name, name.replace("-", " ").capitalize())


def source(ref: str, reg: catalog.Registry | None = None) -> Icon:
    """The catalogue icon a web glyph is drawn from."""
    reg = reg or catalog.load()
    ctx, name = ref.split("/", 1)
    return reg.entries[ctx][name]


def svg(name: str, reg: catalog.Registry | None = None, size: int = SIZE) -> str:
    """One web glyph: the icon's Symbol in currentColor, the full drawing at
    24 px, the hand-tuned small one at 16."""
    icon = source(GLYPHS[name], reg)
    return line(icon.symbolic_glyph, size, title(name))


def moved(ref: str) -> str | None:
    """The web family meaning drawn from catalogue icon `ref`, once the glyph has moved
    into ``icons/`` (docs/STYLES.md); its line file draws the same paths."""
    return next((m.name for m in FAMILY.values() if m.source == ref), None)


def export(root: Path) -> int:
    """Write every web glyph and ``index.json`` under ``root``; return the SVG count."""
    reg = catalog.load()
    (root / str(SMALL)).mkdir(parents=True, exist_ok=True)
    index = []
    for name, ref in GLYPHS.items():
        (root / f"{name}.svg").write_text(svg(name, reg), encoding="utf-8")
        (root / str(SMALL) / f"{name}.svg").write_text(svg(name, reg, SMALL), encoding="utf-8")
        small = f"{SMALL}/{name}.svg"
        entry = {"name": name, "title": title(name), "source": ref, "file": f"{name}.svg", "file_16": small}
        if family := moved(ref):
            entry["family"] = family
        index.append(entry)
    (root / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return 2 * len(GLYPHS)
