"""Theme marks for the static-site themes: the drawings no beonux icon had.

Every theme's sample brand is the theme's own name, so its mark has to say
what the theme is for, not just name a broad category (owner decision,
2026-12-20). Each drawing is one idea on the 24-unit grid (Design Guidelines
0.0.4, Icons, "Drawing glyphs", p. 35): keylines of a 20 circle, 18 square,
16 x 20 portrait or 20 x 16 landscape, the shield's weight, at most 12
strokes, round caps and joins, no text. A ``small=`` drawing is the
hand-tuned 16 and 24 px version ("Sizes", p. 35). Meanings that beonux
already draws are not redrawn here: ``beonux_icons.marks`` points at those
glyphs (the waveform, the shield).
"""

from __future__ import annotations

import math

from .base import circ, drawn, poly, rect
from .symbols_web import CLOUD


def ellipse(cx: float, cy: float, rx: float, ry: float, deg: float) -> str:
    """A closed ellipse, its long axis turned `deg` degrees from east."""
    dx, dy = rx * math.cos(math.radians(deg)), rx * math.sin(math.radians(deg))
    a, b = f"{cx - dx:.2f} {cy - dy:.2f}", f"{cx + dx:.2f} {cy + dy:.2f}"
    return f"M{a}A{rx} {ry} {deg} 1 0 {b}A{rx} {ry} {deg} 1 0 {a}Z"


def star(cx: float, cy: float, outer: float, inner: float) -> str:
    """A closed five-point star, one point up."""
    pts: list[float] = []
    for i in range(10):
        r = outer if i % 2 == 0 else inner
        a = math.radians(-90 + 36 * i)
        pts += [round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2)]
    return poly(*pts, closed=True)


def sparkle(cx: float, cy: float, r: float) -> str:
    """A closed four-point sparkle: concave sides meeting at four tips."""
    k = r * 0.25
    return (
        f"M{cx} {cy - r}C{cx + k} {cy - k} {cx + k} {cy - k} {cx + r} {cy}"
        f"C{cx + k} {cy + k} {cx + k} {cy + k} {cx} {cy + r}"
        f"C{cx - k} {cy + k} {cx - k} {cy + k} {cx - r} {cy}"
        f"C{cx - k} {cy - k} {cx - k} {cy - k} {cx} {cy - r}Z"
    )


# --- Knowledge ---------------------------------------------------------------
# Academic: a mortarboard, its tassel hanging, over an open book.
_BOOK_LOW = "M3.5 15.5C6.5 14.5 9.5 14.7 12 16.2C14.5 14.7 17.5 14.5 20.5 15.5V20C17.5 19 14.5 19.3 12 21C9.5 19.3 6.5 19 3.5 20Z"
ACADEMIC = drawn(
    fill=(poly(12, 2.5, 21.5, 6.5, 12, 10.5, 2.5, 6.5, closed=True), _BOOK_LOW),
    line=("M21.5 6.5V11", "M7 8.6V11.5C9.8 13 14.2 13 17 11.5V8.6", "M12 16.2V21"),
    small=drawn(
        fill=(poly(12, 2.5, 22, 7, 12, 11.5, 2, 7, closed=True), _BOOK_LOW),
        line="M22 7V12",
    ),
)
# Docs: an open manual with a search lens on its right-hand page.
DOCS = drawn(
    fill="M2 5.5C5.2 4.4 8.8 4.6 12 6.8C15.2 4.6 18.8 4.4 22 5.5V18.5C18.8 17.4 15.2 17.6 12 19.8C8.8 17.6 5.2 17.4 2 18.5Z",
    line=("M12 6.8V19.8", "M5 9.5H9M5 12.5H9", circ(16.3, 11, 2.6), "M18.2 12.9L19.8 14.5"),
    small=drawn(
        fill="M1.5 5.5C4.9 4.3 8.6 4.5 12 7C15.4 4.5 19.1 4.3 22.5 5.5V19C19.1 17.8 15.4 18 12 20.5C8.6 18 4.9 17.8 1.5 19Z",
        line=("M12 7V20.5", circ(16.5, 11.5, 2.8)),
    ),
)
# Specification: a sheet with its dimension lines, measured on two sides.
SPECIFICATION = drawn(
    fill=rect(7.5, 7, 13, 14, 1.8),
    line=(
        "M7.5 3.5H20.5",
        "M7.5 2.5V4.5M20.5 2.5V4.5",
        "M3.5 7V21",
        "M2.5 7H4.5M2.5 21H4.5",
        "M10.5 11H17.5M10.5 14.5H17.5M10.5 18H14.5",
    ),
    small=drawn(fill=rect(8, 7.5, 13, 14, 1.8), line=("M8 3H21", "M3 7.5V21.5", "M11 12H18M11 16.5H18")),
)
# Research: a microscope, its tube tilted over the stage.
RESEARCH = drawn(
    fill=poly(6, 6, 9.5, 3.5, 14.5, 11, 11, 13.5, closed=True),
    line=(
        "M12.8 12.3L14.3 14.6",
        "M7.5 16.5H14.5",
        "M14.8 7.8C18.5 9 20 12.5 19 16.5C18.5 18.5 17 19.8 15.5 20.5",
        "M4.5 20.5H19.5",
    ),
    small=drawn(
        fill=poly(4.5, 6.5, 9, 3, 15.5, 11.5, 11, 15, closed=True),
        line=("M15.5 8C20 10.5 21 16 17 20.5", "M3.5 20.5H20.5"),
    ),
)
# Science: an atom, three orbits round a nucleus.
SCIENCE = drawn(
    line=(ellipse(12, 12, 9.5, 3.6, 0), ellipse(12, 12, 9.5, 3.6, 60), ellipse(12, 12, 9.5, 3.6, 120)),
    dot=circ(12, 12, 1.4),
    small=drawn(
        line=(ellipse(12, 12, 10.5, 3.4, 0), ellipse(12, 12, 10.5, 3.4, 60), ellipse(12, 12, 10.5, 3.4, 120)),
        dot=circ(12, 12, 1.4),
    ),
)
# Blog: a quill, its feather barbed, over the line it writes.
BLOG = drawn(
    fill="M20.5 3.5C13 3.8 8 8.5 7.5 16.5C14.5 16 19.5 11 20.5 3.5Z",
    line=("M4 20L14 10", "M11.5 13.5H14.5M14 9.5H17", "M13 20.5H20"),
    small=drawn(
        fill="M20.5 3C12.5 3.4 7.5 8.5 7 17C14.5 16.5 20 11 20.5 3Z", line=("M3.5 20.5L13.5 10.5", "M13 20.5H20.5")
    ),
)

# --- Technology --------------------------------------------------------------
# CLI: a terminal window, its prompt and a waiting cursor.
CLI = drawn(
    fill=rect(2.5, 3.5, 19, 17, 2.5),
    line=("M2.5 7.5H21.5", poly(6.5, 11, 9.5, 13.5, 6.5, 16), "M12 16H16.5"),
    small=drawn(fill=rect(2, 3.5, 20, 17, 2.5), line=(poly(5.5, 8.5, 9.5, 12, 5.5, 15.5), "M12 15.5H17.5")),
)
# IDE: an editor window, its line-number gutter and indented code.
IDE = drawn(
    fill=rect(2.5, 3.5, 19, 17, 2.5),
    line=("M2.5 7.5H21.5", "M7 7.5V20.5", "M10 11H15M12.5 14H18.5M10 17H13.5"),
    small=drawn(fill=rect(2, 3.5, 20, 17, 2.5), line=("M7.5 3.5V20.5", "M11 9H16M13.5 12.5H19M11 16H15")),
)
# App: a phone with a grid of apps on its screen.
APP = drawn(
    fill=rect(6, 2.5, 12, 19, 3),
    line="M10.5 18.5H13.5",
    dot=(circ(9.8, 7.5, 1.3), circ(14.2, 7.5, 1.3), circ(9.8, 11.9, 1.3), circ(14.2, 11.9, 1.3)),
    small=drawn(
        fill=rect(5.5, 2, 13, 20, 3),
        dot=(circ(9.5, 8, 1.4), circ(14.5, 8, 1.4), circ(9.5, 13, 1.4), circ(14.5, 13, 1.4)),
    ),
)
# AI: a processor die with a sparkle on it, the model at work.
AI = drawn(
    fill=(rect(5, 5, 14, 14, 3), sparkle(12, 12, 4.5)),
    line=("M9.5 2V5M14.5 2V5", "M9.5 19V22M14.5 19V22", "M2 9.5H5M2 14.5H5", "M19 9.5H22M19 14.5H22"),
    small=drawn(
        fill=(rect(5, 5, 14, 14, 2.5), sparkle(12, 12, 5)),
        line=("M9 1.5V5M15 1.5V5", "M9 19V22.5M15 19V22.5", "M1.5 9H5M1.5 15H5", "M19 9H22.5M19 15H22.5"),
    ),
)
# Platform: a hub with four services plugged into it.
PLATFORM = drawn(
    fill=rect(8.5, 8.5, 7, 7, 1.8),
    line=(
        circ(4.5, 4.5, 2),
        circ(19.5, 4.5, 2),
        circ(4.5, 19.5, 2),
        circ(19.5, 19.5, 2),
        "M6 6L8.6 8.6M18 6L15.4 8.6M6 18L8.6 15.4M18 18L15.4 15.4",
    ),
    small=drawn(
        fill=rect(8.5, 8.5, 7, 7, 1.5),
        line=(
            circ(4, 4, 2.2),
            circ(20, 4, 2.2),
            circ(4, 20, 2.2),
            circ(20, 20, 2.2),
            "M5.6 5.6L8.5 8.5M18.4 5.6L15.5 8.5M5.6 18.4L8.5 15.5M18.4 18.4L15.5 15.5",
        ),
    ),
)
# Generator: a stack of pages, the front one struck by a bolt.
GENERATOR = drawn(
    fill=(
        rect(4.5, 6.5, 12, 15, 2),
        poly(11.5, 8.5, 7.5, 14.5, 10.5, 14.5, 9.5, 19.5, 13.5, 13, 10.5, 13, closed=True),
    ),
    line="M8 3.5H17.5C18.6 3.5 19.5 4.4 19.5 5.5V17",
    small=drawn(
        fill=(rect(3.5, 6, 13, 16, 2), poly(11.5, 7.5, 6.5, 15, 10, 15, 9, 20.5, 14, 13, 10.5, 13, closed=True)),
        line="M7.5 3H18.5C19.6 3 20.5 3.9 20.5 5V17.5",
    ),
)
# SaaS: the beonux cloud with a renewal loop in it, software by subscription.
SAAS = drawn(
    fill=CLOUD.fill,
    line=("M15.2 13.2A3.2 3.2 0 1 1 13.6 10.4", poly(14, 8.5, 13.6, 10.5, 15.6, 11)),
    small=drawn(fill=CLOUD.fill, line="M15.5 13.3A3.5 3.5 0 1 1 12 9.8"),
)
# Opensource: code brackets round a heart, code shared with love.
OPENSOURCE = drawn(
    fill="M12 17C9.3 15.3 7.5 13.5 7.5 11.2C7.5 9.7 8.7 8.5 10.1 8.5C11 8.5 11.6 9 12 9.6C12.4 9 13 8.5 13.9 8.5C15.3 8.5 16.5 9.7 16.5 11.2C16.5 13.5 14.7 15.3 12 17Z",
    line=(poly(6, 6, 2, 12, 6, 18), poly(18, 6, 22, 12, 18, 18)),
)
# Font: the em square of a type designer, its x-height and baseline guides,
# and the text cursor set in it.
FONT = drawn(
    fill=rect(2.5, 2.5, 19, 19, 2.5),
    line=(
        "M2.5 8.5H21.5",
        "M2.5 15.5H21.5",
        poly(9.5, 5.5, 12, 6.5, 14.5, 5.5),
        "M12 6.5V17.5",
        poly(9.5, 18.5, 12, 17.5, 14.5, 18.5),
    ),
    small=drawn(
        fill=rect(2, 2, 20, 20, 2.5),
        line=("M2 15.5H22", poly(9, 5.5, 12, 6.5, 15, 5.5), "M12 6.5V17.5", poly(9, 18.5, 12, 17.5, 15, 18.5)),
    ),
)
# Dashboard: a console of panels, a sidebar, a trend and bars.
DASHBOARD = drawn(
    fill=rect(2.5, 3.5, 19, 17, 2.5),
    line=(
        "M8 3.5V20.5",
        "M8 11.5H21.5",
        poly(10.5, 9, 13, 6.5, 15.5, 8, 19, 5.5),
        "M11.5 17.5V15M14.5 17.5V13.5M17.5 17.5V14.5",
    ),
    small=drawn(fill=rect(2, 3.5, 20, 17, 2.5), line=("M8 3.5V20.5", "M11.5 16.5V12.5M15 16.5V8.5M18.5 16.5V11")),
)
# Data: a scatter of points on its axes.
DATA = drawn(
    line="M4 3.5V20H20.5",
    dot=(circ(8, 15.5, 1.4), circ(10.5, 11, 1.4), circ(13.5, 13.5, 1.4), circ(16, 8.5, 1.4), circ(18.5, 5.5, 1.4)),
    small=drawn(line="M3.5 3V20.5H21", dot=(circ(8.5, 15, 1.4), circ(12.5, 10.5, 1.4), circ(17.5, 6.5, 1.4))),
)

# --- Money -------------------------------------------------------------------
# Banking: a bank, its pediment with an oculus, four columns on two steps.
BANKING = drawn(
    fill=poly(12, 2.5, 21, 7.5, 3, 7.5, closed=True),
    line=("M4.5 10H19.5", "M6.5 10V16.5M10 10V16.5M14 10V16.5M17.5 10V16.5", "M4.5 18.5H19.5", "M3 21H21"),
    dot=circ(12, 5.5, 1),
    small=drawn(
        fill=poly(12, 2.5, 21.5, 8, 2.5, 8, closed=True),
        line=("M6 11V17.5M12 11V17.5M18 11V17.5", "M3 20.5H21"),
    ),
)
# Accounting: a column of figures summed, ruled off with a double total line.
ACCOUNTING = drawn(
    line=(
        "M10.5 4H19.5",
        "M13 7.5H19.5",
        "M3.5 11H7.5M5.5 9V13",
        "M11 11H19.5",
        "M3.5 14.5H19.5",
        "M12 18H19.5",
        "M3.5 21H19.5",
    ),
    small=drawn(line=("M11 4.5H20.5", "M3 10H8M5.5 7.5V12.5", "M12 10H20.5", "M3 15H20.5", "M3 20H20.5")),
)
# Investment: three candlesticks climbing.
INVESTMENT = drawn(
    fill=(rect(4.5, 12.5, 3, 5, 0.6), rect(10.5, 8.5, 3, 6, 0.6), rect(16.5, 4.5, 3, 6, 0.6)),
    line=("M6 10V12.5M6 17.5V20", "M12 6V8.5M12 14.5V17", "M18 2V4.5M18 10.5V13"),
    small=drawn(
        fill=(rect(3, 13, 4.5, 6, 0.8), rect(9.75, 8.5, 4.5, 7, 0.8), rect(16.5, 4, 4.5, 7, 0.8)),
        line=("M5.25 19V21.5", "M12 6V8.5", "M18.75 11V13.5"),
    ),
)
# Payments: a card paying by touch, the contactless waves beside it.
PAYMENTS = drawn(
    fill=rect(2, 7, 13, 9.5, 2),
    line=("M2 10.5H15", "M5 13.5H8", "M17.6 8.6A4.4 4.4 0 0 1 17.6 14.9", "M19.9 6.3A7.6 7.6 0 0 1 19.9 17.2"),
    small=drawn(
        fill=rect(1.5, 6.5, 13.5, 10.5, 2),
        line=("M1.5 10.5H15", "M17.8 8.4A5 5 0 0 1 17.8 15.1", "M20.4 5.8A8.6 8.6 0 0 1 20.4 17.7"),
    ),
)
# Advisor: a signpost, two ways to choose between.
ADVISOR = drawn(
    fill=(
        poly(11, 4, 18, 4, 20.5, 6.5, 18, 9, 11, 9, closed=True),
        poly(13, 11.5, 6, 11.5, 3.5, 14, 6, 16.5, 13, 16.5, closed=True),
    ),
    line=("M12 2V4M12 9V11.5M12 16.5V21", "M8.5 21H15.5"),
)

# --- Life and work -----------------------------------------------------------
# Consulting: an expert and the advice in a speech bubble.
CONSULTING = drawn(
    fill="M14 3.5H19.5A1.5 1.5 0 0 1 21 5V9A1.5 1.5 0 0 1 19.5 10.5H16.5L14 12.5V10.5A1.5 1.5 0 0 1 12.5 9V5A1.5 1.5 0 0 1 14 3.5Z",
    line=(circ(8, 10, 2.6), "M3 20.5C3 17 5.2 15 8 15C10.8 15 13 17 13 20.5"),
    dot=(circ(15, 7, 0.9), circ(18.5, 7, 0.9)),
    small=drawn(
        fill="M13.5 2.5H20A1.5 1.5 0 0 1 21.5 4V9A1.5 1.5 0 0 1 20 10.5H16.5L13.5 13V10.5A1.5 1.5 0 0 1 12 9V4A1.5 1.5 0 0 1 13.5 2.5Z",
        line=(circ(7.5, 10.5, 2.8), "M2.5 21C2.5 17.5 4.7 15.5 7.5 15.5C10.3 15.5 12.5 17.5 12.5 21"),
    ),
)
# Club: a sports club's roundel, a star in its ring.
CLUB = drawn(
    line=(circ(12, 12, 9.5), circ(12, 12, 6.5), star(12, 12.4, 4.2, 1.8)),
    small=drawn(line=(circ(12, 12, 10), star(12, 12.6, 6, 2.6))),
)
# Planner: a calendar with a day ticked off.
PLANNER = drawn(
    fill=rect(3.5, 5, 17, 15.5, 2.5),
    line=("M3.5 9.5H20.5", "M8 3V7M16 3V7", poly(8.5, 14.5, 11, 17, 15.5, 12.5)),
    small=drawn(
        fill=rect(3, 4.5, 18, 17, 2.5), line=("M8 2.5V6.5M16 2.5V6.5", poly(7.5, 13.5, 10.5, 16.5, 16.5, 10.5))
    ),
)
# Portfolio: a gallery wall, one large frame with a star and two small.
PORTFOLIO = drawn(
    fill=(rect(2.5, 3.5, 11, 17, 2), rect(15.5, 3.5, 6, 7.5, 1.5), rect(15.5, 13, 6, 7.5, 1.5)),
    line=star(8, 12.4, 3.6, 1.5),
)
# Product: a rocket at launch.
PRODUCT = drawn(
    fill="M12 2.5C15 4.5 16.5 8 16.5 12V16.5H7.5V12C7.5 8 9 4.5 12 2.5Z",
    line=(
        circ(12, 9.5, 1.8),
        "M7.5 12.5L4.5 15.5V19.5L7.5 17.5",
        "M16.5 12.5L19.5 15.5V19.5L16.5 17.5",
        "M10.5 19V21.5M13.5 19V21.5",
    ),
    small=drawn(
        fill="M12 2C15.3 4.2 17 8 17 12.5V17H7V12.5C7 8 8.7 4.2 12 2Z",
        line=(circ(12, 9.5, 2), "M7 13L4 16V20L7 18", "M17 13L20 16V20L17 18", "M12 19.5V22"),
    ),
)
# Ecommerce: a shopfront, a scalloped awning over its door.
_AWNING = (
    "M3 8.5L4.5 4H19.5L21 8.5A2.25 2.25 0 0 1 16.5 8.5A2.25 2.25 0 0 1 12 8.5"
    "A2.25 2.25 0 0 1 7.5 8.5A2.25 2.25 0 0 1 3 8.5Z"
)
ECOMMERCE = drawn(
    fill=_AWNING,
    line=("M4.5 11V20.5H19.5V11", "M10 20.5V15.5H14V20.5"),
    small=drawn(
        fill="M2.5 9L4 3.5H20L21.5 9A3.17 3.17 0 0 1 15.17 9A3.17 3.17 0 0 1 8.83 9A3.17 3.17 0 0 1 2.5 9Z",
        line=("M4 12V21H20V12", "M10 21V16H14V21"),
    ),
)
