"""Mimetype glyphs, part two: source code, markup and build files.

Languages share the braces where no honest metaphor exists; a family
gets its own mark only when the metaphor is beonux's own (indentation
for Python, a cut gem for Ruby, a header bar for C headers).
"""

from .base import circ, drawn, poly, rect

LBRACE = "M9 5C7.4 5 7 5.8 7 7.5V10C7 11.2 6.4 12 5 12C6.4 12 7 12.8 7 14V16.5C7 18.2 7.4 19 9 19"
RBRACE = "M15 5C16.6 5 17 5.8 17 7.5V10C17 11.2 17.6 12 19 12C17.6 12 17 12.8 17 14V16.5C17 18.2 16.6 19 15 19"

SOURCE = drawn(line=(LBRACE, RBRACE), dot=circ(12, 12, 1.2))
SOURCE_PLUS = drawn(line=(LBRACE, RBRACE, "M12 9.8V14.2M9.8 12H14.2"))
# Data (JSON): braces holding a key-value colon.
DATA = drawn(line=(LBRACE, RBRACE), dot=(circ(12, 9.8, 1.1), circ(12, 14.2, 1.1)))
# Header: the braces sit under a header bar.
HEADER = drawn(
    line=(
        "M5 4.5H19",
        "M9 8C7.6 8 7.2 8.7 7.2 10V12C7.2 13 6.6 13.5 5.4 13.5C6.6 13.5 7.2 14 7.2 15V17.2C7.2 18.6 7.6 19.5 9 19.5",
        "M15 8C16.4 8 16.8 8.7 16.8 10V12C16.8 13 17.4 13.5 18.6 13.5C17.4 13.5 16.8 14 16.8 15V17.2"
        "C16.8 18.6 16.4 19.5 15 19.5",
    ),
    dot=circ(12, 13.5, 1.1),
)
# Python: told by its indentation, steps of nested lines.
INDENT = drawn(
    line=("M5 6H12.5", "M8.5 10H18", "M12 14H19", "M8.5 18H15"),
)
RUBY = drawn(
    fill="M8 5H16L19.5 9.5L12 19.5L4.5 9.5Z",
    line=("M4.5 9.5H19.5", poly(9.5, 9.5, 12, 19.5, 14.5, 9.5), poly(8, 5, 9.5, 9.5, 12, 5, 14.5, 9.5, 16, 5)),
)
MARKUP = drawn(line=(poly(8, 7.5, 4, 12, 8, 16.5), poly(16, 7.5, 20, 12, 16, 16.5), "M13.6 5.5L10.4 18.5"))
# Web page: the globe, meridian and equator.
WEB = drawn(
    fill=circ(12, 12, 8),
    line=("M12 4C9.4 6.2 9.4 17.8 12 20C14.6 17.8 14.6 6.2 12 4Z", "M4 12H20"),
)
# Stylesheet: the paint roller.
STYLE = drawn(
    fill=(rect(4, 4, 12.5, 5, 1.5), rect(10.5, 14.5, 3, 6, 1)),
    line="M16.5 6.5H18.5C19.3 6.5 19.5 7 19.5 7.5V10.5C19.5 11.3 19 11.5 18.5 11.5H13C12.3 11.5 12 11.9 12 12.5V14.5",
)
# Build files: bricks laid into a wall.
BUILD = drawn(fill=(rect(4, 13, 7.5, 6, 1.2), rect(12.5, 13, 7.5, 6, 1.2), rect(8.25, 5.5, 7.5, 6, 1.2)))
# TeX: the radical sign of typeset mathematics.
TEX = drawn(line=poly(4, 13, 6.2, 11.8, 9, 19, 12.5, 5.5, 20, 5.5), dot=circ(16, 13.5, 1.3))
BIBLIOGRAPHY = drawn(
    fill=(rect(4.5, 6, 4, 14, 1), rect(9.5, 4, 4, 16, 1), "M14.8 7.6L18.2 6.7L21 18.4L17.6 19.3Z"),
    line=("M6.5 9V10.5", "M11.5 7V8.5"),
    small=drawn(
        fill=(rect(4, 5, 4.5, 15, 1), rect(9.75, 3.5, 4.5, 16.5, 1), "M15.3 7.4L18.8 6.5L21.3 18.6L17.8 19.5Z")
    ),
)
SUBTITLES = drawn(
    fill=rect(3.5, 5, 17, 14, 2.2),
    line=("M7 12.5H17", "M9 15.5H15"),
)
