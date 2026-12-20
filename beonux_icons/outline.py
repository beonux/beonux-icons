"""Turn stroked `-symbolic` drawings into filled outlines.

GTK recolours symbolic icons by forcing `fill` on every path, so a stroked
path renders as a filled blob (closed shapes) or not at all (open lines).
Every symbolic icon is therefore shipped as outlines, like Adwaita's.
Status classes (`error`, `warning`, `success`) go on each path, where GTK's
recolouring stylesheet looks for them.

Skia returns a union's contours in an order that differs between
platforms; the contours of each path are put in one fixed order (a
fill does not depend on it), so every platform writes the same file.

Needs picosvg (skia-pathops): `make venv` installs it into .venv.
"""

from __future__ import annotations

import re
from functools import cache

from picosvg.svg import SVG

PATH_TAG = re.compile(r"<path ")
TITLE = re.compile(r"<title>.*?</title>")
PATH_D = re.compile(r' d="([^"]*)"')
CONTOUR = re.compile(r"\s*(?=M)")


def canonical(svg: str) -> str:
    """Each path's contours in sorted order."""
    return PATH_D.sub(lambda m: ' d="' + " ".join(sorted(filter(None, CONTOUR.split(m.group(1))))) + '"', svg)


@cache
def outline(svg: str, cls: str | None = None) -> str:
    """The same icon as filled `currentColor` outlines, with its title kept."""
    title = TITLE.search(svg)
    pico = SVG.fromstring(svg).topicosvg().tostring(pretty_print=False)
    pico = canonical(pico.replace("<defs/>", ""))
    if cls:
        pico = PATH_TAG.sub(f'<path class="{cls}" ', pico)
    if title:
        pico = pico.replace(">", ">" + title.group(0), 1)
    return pico + "\n"
