"""Menu category glyphs (applications-*): one meaning per category."""

from dataclasses import replace

from .apps_system import screen
from .base import circ, drawn, poly, rect

ACCESSORIES = drawn(
    line=(
        circ(7, 17, 2.6),
        circ(17, 17, 2.6),
        "M8.6 15L16.2 4.5",
        "M15.4 15L7.8 4.5",
    ),
)
UTILITIES = drawn(
    fill=(
        "M14.5 3.8A4.8 4.8 0 0 0 10.2 10.2L4.4 16C3.6 16.8 3.6 18.1 4.4 18.9L5.1 19.6C5.9 20.4 7.2 20.4 8 19.6"
        "L13.8 13.8A4.8 4.8 0 0 0 20.2 9.5L17.5 12.2L14.6 11.4L13.8 8.5L16.5 5.8A4.8 4.8 0 0 0 14.5 3.8Z"
    ),
)
EDUCATION = drawn(
    fill=poly(12, 5, 20.5, 9, 12, 13, 3.5, 9, closed=True),
    line=("M7 11.4V15.5C7 17.2 9.2 18.6 12 18.6C14.8 18.6 17 17.2 17 15.5V11.4", "M20.5 9V14.5"),
)
GRAPHICS = drawn(
    fill="M12 3.8L17.2 10.5L15 17.5H9L6.8 10.5Z",
    line=("M12 3.8V9.8", circ(12, 11.6, 1.6), "M8.5 20.2H15.5"),
)
MATHS = drawn(
    line=(
        "M8 5.5V10.5M5.5 8H10.5",
        "M13.5 8H18.5",
        "M6.2 14L9.8 17.6M9.8 14L6.2 17.6",
        "M13.5 14.3H18.5M13.5 17.3H18.5",
    ),
)
MULTIMEDIA = drawn(fill=circ(12, 12, 8), line=poly(10.2, 8.6, 15.4, 12, 10.2, 15.4, closed=True))
OFFICE = drawn(
    fill=rect(3.5, 7.5, 17, 12, 2.5),
    line=("M9 7.5V6C9 5.2 9.7 4.5 10.5 4.5H13.5C14.3 4.5 15 5.2 15 6V7.5", "M3.5 12.5H20.5"),
    dot=rect(10.8, 11.3, 2.4, 2.4, 0.6),
)
OTHER = drawn(fill=rect(3.5, 3.5, 17, 17, 4), dot=(circ(8, 12, 1.3), circ(12, 12, 1.3), circ(16, 12, 1.3)))
SCIENCE = drawn(
    fill="M10 4V9.2L5.1 17.8C4.4 19 5.3 20.5 6.7 20.5H17.3C18.7 20.5 19.6 19 18.9 17.8L14 9.2V4Z",
    line=("M8.5 4H15.5", "M7.2 15H16.8"),
    dot=circ(11, 17.6, 1),
)
SYSTEM = screen(line=(circ(12, 10.5, 2.4), "M12 6.6V7.6M12 13.4V14.4M8.1 10.5H9.1M14.9 10.5H15.9"))
ENGINEERING = drawn(
    fill=poly(4.5, 4.5, 4.5, 19.5, 19.5, 19.5, closed=True),
    line=(poly(8, 11.5, 8, 16, 12.5, 16, closed=True), "M7.5 19.5V17.8M10.5 19.5V17.8M13.5 19.5V17.8M16.5 19.5V17.8"),
    small=drawn(
        fill=poly(4.5, 4.5, 4.5, 19.5, 19.5, 19.5, closed=True), line=poly(8, 11.5, 8, 16, 12.5, 16, closed=True)
    ),
)

# --- 16 and 24 px drawings: one bold idea each ---------------------------
EDUCATION = replace(EDUCATION, small=drawn(fill=EDUCATION.fill, line=EDUCATION.line[0]))
GRAPHICS = replace(GRAPHICS, small=drawn(fill=GRAPHICS.fill, line="M12 3.8V10"))
MATHS = replace(MATHS, small=drawn(line=("M8 4.5V12.5M4 8.5H12", "M12 15H20M12 19H20")))
OFFICE = replace(OFFICE, small=drawn(fill=OFFICE.fill, line=OFFICE.line[0]))
OTHER = replace(OTHER, small=drawn(fill=(circ(5.5, 12, 1.8), circ(12, 12, 1.8), circ(18.5, 12, 1.8))))
SCIENCE = replace(SCIENCE, small=drawn(fill=SCIENCE.fill, line=SCIENCE.line))
SYSTEM = replace(SYSTEM, small=screen(line=circ(12, 10.5, 2.6)))
