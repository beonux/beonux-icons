"""Theme marks for the static-site themes: the drawings no beonux icon had.

Each is one idea on the 24-unit grid (Design Guidelines 0.0.4, Icons,
"Drawing glyphs", p. 35): keylines of a 20 circle, 18 square, 16 x 20
portrait or 20 x 16 landscape, the shield's weight, at most 12 strokes,
round caps and joins, no text. A ``small=`` drawing is the hand-tuned 16
and 24 px version ("Sizes", p. 35). Meanings that beonux already draws are
not redrawn here: ``beonux_icons.marks`` points at those glyphs.
"""

from dataclasses import replace

from .base import circ, g, poly, rect

# --- Knowledge ---------------------------------------------------------
# Library: three spines on a shelf, the last one leaning.
LIBRARY = g(
    fill=(
        rect(4, 4.5, 4, 15, 1.2),
        rect(9.5, 7, 4, 12.5, 1.2),
        poly(14.6, 9, 18.2, 8, 20.7, 18.4, 17.1, 19.4, closed=True),
    ),
    line=("M5.5 8H6.5", "M11 10.5H12"),
)
# Docs: a page of a guide, with index tabs down its edge.
DOCS = g(
    fill=rect(4.5, 3.5, 12, 17, 2),
    line=(
        "M16.5 6H18.5C19.1 6 19.5 6.4 19.5 7V9.5C19.5 10.1 19.1 10.5 18.5 10.5H16.5",
        "M16.5 12.5H18.5C19.1 12.5 19.5 12.9 19.5 13.5V16C19.5 16.6 19.1 17 18.5 17H16.5",
        "M7.5 8H13.5M7.5 11.5H13.5M7.5 15H11",
    ),
    small=g(
        fill=rect(4, 3.5, 11.5, 17, 2),
        line=("M15.5 5.5H18.5C19.1 5.5 19.5 5.9 19.5 6.5V10.5H15.5", "M15.5 13H19.5V17C19.5 17.6 19.1 18 18.5 18H15.5"),
    ),
)
# Specification: a portrait sheet with a drafting set-square on it.
SPECIFICATION = g(
    fill=rect(5, 3.5, 14, 17, 2.2),
    line=(poly(8.5, 7.5, 8.5, 16.5, 15.5, 16.5, closed=True), "M8.5 13.5H11.5"),
    small=g(fill=rect(5, 3.5, 14, 17, 2.2), line=poly(8.5, 7.5, 8.5, 16.5, 15.5, 16.5, closed=True)),
)
# Research: a lens over a rising line of findings.
RESEARCH = g(
    fill=circ(10.5, 10.5, 6.5),
    line=("M15.3 15.3L20 20", poly(7, 12.5, 9.3, 9.8, 11.3, 11.5, 14, 8.2)),
)
# Blog: a pencil writing a line.
BLOG = g(
    fill="M15.6 4.4L19.6 8.4L9.4 18.6L4.5 19.5L5.4 14.6Z",
    line=("M13.3 6.7L17.3 10.7", "M13.5 19.5H19.5"),
)

# --- Technology ----------------------------------------------------------
# Platform: three modules stacked on a base.
PLATFORM = g(
    fill=(rect(3.5, 11.5, 7, 5, 1.4), rect(13.5, 11.5, 7, 5, 1.4), rect(8.5, 4, 7, 5, 1.4)),
    line="M3.5 19.5H20.5",
)
# AI: a large four-point sparkle and a small one.
AI = g(
    fill=(
        "M10.5 5C11.1 9.6 12.9 11.4 17.5 12C12.9 12.6 11.1 14.4 10.5 19C9.9 14.4 8.1 12.6 3.5 12"
        "C8.1 11.4 9.9 9.6 10.5 5Z"
    ),
    line="M17.5 3.5C17.7 5.1 18.4 5.8 20 6C18.4 6.2 17.7 6.9 17.5 8.5C17.3 6.9 16.6 6.2 15 6C16.6 5.8 17.3 5.1 17.5 3.5Z",
)
# Generator: a bolt, the spark that makes the pages.
GENERATOR = g(fill=poly(13.5, 3.5, 5.5, 13.5, 11.5, 13.5, 10.5, 20.5, 18.5, 10.5, 12.5, 10.5, closed=True))
# SaaS: software as a cloud, on the landscape keyline.
SAAS = g(fill="M7.5 18.5A4.5 4.5 0 0 1 6.6 9.6A6 6 0 0 1 17.6 9.3A4.6 4.6 0 0 1 17 18.5Z")

# --- Money -----------------------------------------------------------------
# Fintech: a wallet with its clasp.
FINTECH = g(
    fill=rect(3.5, 5.5, 16, 14, 2.4),
    line="M20.5 10H16.5C15.1 10 14 11.1 14 12.5C14 13.9 15.1 15 16.5 15H20.5Z",
    dot=circ(16.6, 12.5, 0.9),
)
# Payments: a card with its stripe.
PAYMENTS = g(
    fill=rect(3, 5.5, 18, 13, 2.4),
    line=("M3 9.5H21", "M6.5 15H10.5"),
)
# Banking: a pediment on three columns.
BANKING = g(
    fill=poly(12, 3.5, 20.5, 8.5, 3.5, 8.5, closed=True),
    line=("M6.5 11V17M12 11V17M17.5 11V17", "M3.5 20H20.5"),
)
# Investment: a rising line that ends in an arrow, on its axes.
INVESTMENT = g(
    line=("M4 4.5V20H20", poly(7.5, 15.5, 11, 11.5, 13.8, 14, 19, 8), poly(15, 8, 19, 8, 19, 12)),
)
# Advisor: a compass, the one who shows the way.
ADVISOR = g(
    fill=circ(12, 12, 8.5),
    line=poly(15.2, 8.8, 13.3, 13.3, 8.8, 15.2, 10.7, 10.7, closed=True),
    dot=circ(12, 12, 0.9),
)
# Consulting: two speech bubbles, a conversation.
CONSULTING = g(
    fill="M5.5 4H13C14.1 4 15 4.9 15 6V10.5C15 11.6 14.1 12.5 13 12.5H8.5L5.5 15V12.5C4.4 12.5 3.5 11.6 3.5 10.5V6C3.5 4.9 4.4 4 5.5 4Z",
    line="M17.5 9H18.5C19.6 9 20.5 9.9 20.5 11V15.5C20.5 16.6 19.6 17.5 18.5 17.5V20L15.5 17.5H11C9.9 17.5 9 16.6 9 15.5V15",
)

# --- Life ------------------------------------------------------------------
# Gym: a dumbbell.
GYM = g(
    fill=(rect(5.5, 6, 3.5, 12, 1.4), rect(15, 6, 3.5, 12, 1.4)),
    line=("M9 12H15", "M3.5 9.5V14.5M20.5 9.5V14.5"),
)
# Cycling: a bicycle.
CYCLING = g(
    line=(
        circ(6.5, 15.5, 3.5),
        circ(17.5, 15.5, 3.5),
        poly(17.5, 15.5, 15, 9, 9.5, 9, 6.5, 15.5, 12, 15.5, 15, 9),
        poly(12, 15.5, 9.5, 9, 8.9, 6.5),
        "M7.5 6.5H10.5",
        "M15 9L14.3 6.5H16.5",
    ),
    small=g(
        line=(circ(6.5, 15.5, 3.5), circ(17.5, 15.5, 3.5), poly(6.5, 15.5, 10, 8.5, 12, 15.5, 15.5, 8.5, 17.5, 15.5))
    ),
)

# --- 16 and 24 px drawings: one bold idea each -----------------------------
LIBRARY = replace(LIBRARY, small=g(fill=(rect(4, 4.5, 4.5, 15, 1.2), rect(10, 7, 4.5, 12.5, 1.2), LIBRARY.fill[2])))
RESEARCH = replace(RESEARCH, small=g(fill=RESEARCH.fill, line=(RESEARCH.line[0], poly(7.5, 12, 10, 9.5, 13.5, 9.5))))
AI = replace(AI, small=g(fill=AI.fill))
INVESTMENT = replace(INVESTMENT, small=g(line=(poly(4, 17, 10, 11, 13.5, 14.5, 20, 8), poly(15, 8, 20, 8, 20, 13))))
