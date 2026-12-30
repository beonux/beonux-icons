"""Mimetype glyphs, part one: text, office and source code.

A type is told apart by metaphor and hue, never by letters or labels.
Office glyphs keep to 5..19 so ``template()`` can frame them in crop
marks; templates reuse the master, shrunk by ``scaled()``.
"""

import re

from .base import Glyph, circ, drawn, merge, poly, rect

_ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}
_TOKEN = re.compile(r"[A-Za-z]|-?\d*\.?\d+")


def _fmt(v: float) -> str:
    text = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def _scale_args(cmd: str, args: list[float], k: float) -> list[float]:
    def from_centre(v: float) -> float:
        return 12 + k * (v - 12)

    if cmd == "A":
        return [args[0] * k, args[1] * k, args[2], args[3], args[4], from_centre(args[5]), from_centre(args[6])]
    return [from_centre(v) for v in args]


def _scale_path(d: str, k: float) -> str:
    """Scale an absolute-command path about the grid centre."""
    tokens, out, i = _TOKEN.findall(d), [], 0
    while i < len(tokens):
        cmd = tokens[i]
        if cmd not in _ARGS:
            raise ValueError(f"relative or unknown command in {d!r}")
        n, i = _ARGS[cmd], i + 1
        while True:
            args = [float(t) for t in tokens[i : i + n]]
            i += n
            out.append(cmd + " ".join(_fmt(v) for v in _scale_args(cmd, args, k)))
            if n == 0 or i >= len(tokens) or tokens[i].isalpha():
                break
    return "".join(out)


def scaled(glyph: Glyph, k: float) -> Glyph:
    """The same drawing, shrunk (or grown) by ``k`` about (12, 12)."""
    return drawn(
        fill=tuple(_scale_path(d, k) for d in glyph.fill),
        line=tuple(_scale_path(d, k) for d in glyph.line),
        dot=tuple(_scale_path(d, k) for d in glyph.dot),
    )


TEMPLATE_MARKS = drawn(line="M3.5 6.5V3.5H6.5M17.5 3.5H20.5V6.5M20.5 17.5V20.5H17.5M6.5 20.5H3.5V17.5")


def template(glyph: Glyph) -> Glyph:
    """A template: the master drawing, set inside four crop marks."""
    return merge(TEMPLATE_MARKS, scaled(glyph, 0.72))


# --- Text ---------------------------------------------------------------
TEXT = drawn(line=("M5.5 6.5H18.5", "M5.5 10.2H18.5", "M5.5 13.9H18.5", "M5.5 17.6H13"))
# Preview / empty: the rhythm of text with nothing written yet.
PREVIEW = drawn(line=("M5.5 7H9.5M12.5 7H18.5", "M5.5 12H11M14 12H18.5", "M5.5 17H8.5M11.5 17H14"))
README = drawn(
    fill="M12 7C10 5.4 7.2 5.2 4.5 5.8V18.2C7.2 17.6 10 17.8 12 19.4C14 17.8 16.8 17.6 19.5 18.2V5.8"
    "C16.8 5.2 14 5.4 12 7Z",
    line="M12 7V19.4",
)
AUTHORS = drawn(
    fill=circ(12, 8.5, 3.5),
    line="M5.5 19.5C5.5 15.7 8.4 13.8 12 13.8S18.5 15.7 18.5 19.5",
)
# Licence: the balance of rights.
COPYING = drawn(
    fill=("M3.5 13.5A2.2 2.2 0 0 0 7.9 13.5Z", "M16.1 13.5A2.2 2.2 0 0 0 20.5 13.5Z"),
    line=(
        "M12 5V19.5",
        "M8.5 19.5H15.5",
        "M5.7 7.5H18.3",
        "M3.5 13.5L5.7 7.5L7.9 13.5",
        "M16.1 13.5L18.3 7.5L20.5 13.5",
    ),
    dot=circ(12, 5, 1.1),
)
INSTALL = drawn(
    line=(
        "M12 4V13.5",
        poly(8.5, 10, 12, 13.5, 15.5, 10),
        "M5 13.5V17.5C5 18.6 5.9 19.5 7 19.5H17C18.1 19.5 19 18.6 19 17.5V13.5",
    )
)
MARKDOWN = drawn(
    line=("M5 6H13", "M9 11.5H19", "M9 16H17"),
    dot=(circ(6, 11.5, 1.1), circ(6, 16, 1.1)),
)
CHANGELOG = drawn(
    line=(
        circ(7, 6.5, 1.6),
        circ(7, 12, 1.6),
        circ(7, 17.5, 1.6),
        "M7 8.1V10.4M7 13.6V15.9",
        "M11 6.5H18.5",
        "M11 12H18.5",
        "M11 17.5H16",
    )
)
PATCH = drawn(
    fill=(rect(4, 4.5, 16, 6.5, 1.6), rect(4, 13, 16, 6.5, 1.6)),
    line=("M8 6.2V9.3M6.4 7.8H9.6", "M12.5 7.8H17", "M6.4 16.3H9.6", "M12.5 16.3H15.5"),
)
TRANSLATION = drawn(
    fill="M5.5 4.5H11.5A2 2 0 0 1 13.5 6.5V10A2 2 0 0 1 11.5 12H8L5.5 14V12A2 2 0 0 1 3.5 10V6.5A2 2 0 0 1 5.5 4.5Z",
    line="M12.5 10.5H18.5A2 2 0 0 1 20.5 12.5V16A2 2 0 0 1 18.5 18H18.5V20L16 18H12.5A2 2 0 0 1 10.5 16V14",
)

# --- Office -------------------------------------------------------------
DOCUMENT = drawn(
    fill=rect(5.5, 5, 5.5, 5.5, 1),
    line=("M13.5 6H18.5", "M13.5 9.5H18.5", "M5.5 13.5H18.5", "M5.5 17.5H15.5"),
)
SPREADSHEET = drawn(
    fill=rect(4.5, 5, 15, 14, 2),
    line=("M4.5 9.7H19.5", "M4.5 14.3H19.5", "M9.5 5V19", "M14.5 9.7V19"),
)
PRESENTATION = drawn(
    fill=rect(4, 4.5, 16, 11, 1.8),
    line=("M12 15.5V18", poly(8.5, 19.8, 12, 18, 15.5, 19.8), poly(7.5, 12, 10.2, 9.3, 12.5, 11.3, 16.5, 7.5)),
)
DRAWING = drawn(
    fill=(rect(4, 15.5, 3, 3, 0.8), rect(17, 5.5, 3, 3, 0.8)),
    line=("M5.5 15.5C6.5 9 17.5 15 18.5 8.5", "M7 17H11", "M13 7H17"),
    dot=(circ(12, 17, 1.1), circ(12, 7, 1.1)),
)
DATABASE = drawn(
    fill="M5.5 6.5C5.5 3.9 18.5 3.9 18.5 6.5V17.5C18.5 20.1 5.5 20.1 5.5 17.5Z",
    line=("M5.5 6.5C5.5 9.1 18.5 9.1 18.5 6.5", "M5.5 12C5.5 14.6 18.5 14.6 18.5 12"),
)
MATH = drawn(
    line=(
        "M8.5 5.5V10.5M6 8H11",
        "M13.5 8H18.5",
        "M6.5 14L10.5 18M10.5 14L6.5 18",
        "M13.5 15H18.5M13.5 17.5H18.5",
    )
)
CHART = drawn(
    fill=(rect(5.5, 12.5, 3.2, 6, 0.8), rect(10.4, 8.5, 3.2, 10, 0.8), rect(15.3, 5, 3.2, 13.5, 0.8)),
    line="M4 20H20",
)
CALENDAR = drawn(
    fill=rect(4.5, 6, 15, 14, 2.2),
    line=("M8.5 4V8M15.5 4V8", "M4.5 10.5H19.5"),
    dot=(circ(8.5, 13.8, 0.9), circ(12, 13.8, 0.9), circ(15.5, 13.8, 0.9), circ(8.5, 17, 0.9), circ(12, 17, 0.9)),
)
ADDRESS_BOOK = drawn(
    fill=rect(5.5, 3.5, 13, 17, 2.2),
    line=(circ(12, 10, 2.2), "M8.5 16.5C8.5 14.6 10 13.5 12 13.5S15.5 14.6 15.5 16.5", "M18.5 7H20M18.5 11H20"),
)
CONTACT = drawn(
    fill=rect(3.5, 5.5, 17, 13, 2.2),
    line=(circ(8.8, 10.3, 1.9), "M6 15.5C6 13.9 7.2 13 8.8 13S11.6 13.9 11.6 15.5", "M14 10H17.5", "M14 13.5H16.5"),
    small=drawn(
        fill=rect(3.5, 5.5, 17, 13, 2.2),
        line=(circ(9, 10.5, 2.2), "M5.8 16C5.8 14.2 7.2 13.2 9 13.2S12.2 14.2 12.2 16", "M14.5 11H17.5"),
    ),
)
# Portable document: a bound reader's page, marked by its ribbon.
PDF = drawn(
    fill=rect(5.5, 4, 13, 16, 2),
    line=("M8.5 12.5H15.5", "M8.5 16H15.5", "M13.5 4V9.5L15.2 8.2L16.9 9.5V4"),
    small=drawn(fill=rect(5.5, 4, 13, 16, 2), line="M12.5 4V12L14.75 10.3L17 12V4"),
)
