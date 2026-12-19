"""Device glyphs, part two: power, network, security and newer hardware.

Same rules as ``devices``: closed shapes in ``fill`` are the satin-silver
body (later shapes sit on top), ``line`` and ``dot`` are graphite detail.
"""

from .base import arc, circ, g, rect

# --- Everyday parts drawn as objects (their Symbols are line art) ----------
BATTERY = g(
    fill=(rect(18.5, 10, 2.5, 4, 0.8), rect(3, 7.5, 16, 9, 2.2)),
    dot=rect(5.3, 9.8, 8.5, 4.4, 1),
)
MICROPHONE = g(
    fill=(rect(8.5, 3, 7, 12.5, 3.5), rect(11, 15.5, 2, 3.5, 0.4), rect(8, 19, 8, 1.8, 0.9)),
    line=("M8.5 7.5H11M8.5 10H11", "M13 7.5H15.5M13 10H15.5"),
    small=g(fill=(rect(8.5, 3, 7, 12.5, 3.5), rect(11, 15.5, 2, 3.5, 0.4), rect(8, 19, 8, 1.8, 0.9))),
)
# Wired network: the square plug on its cable, contacts showing.
NETWORK_WIRED = g(
    fill=(rect(10.5, 15, 3, 6, 1), "M6.5 5H17.5V13C17.5 14.1 16.6 15 15.5 15H8.5C7.4 15 6.5 14.1 6.5 13Z"),
    line=("M9 5V7.5M11 5V7.5M13 5V7.5M15 5V7.5", "M10 11.5H14"),
)
# Router: a low slab, two antennas, a row of status lights.
NETWORK_ROUTER = g(
    fill=(rect(5.5, 3.5, 1.8, 9, 0.9), rect(16.7, 3.5, 1.8, 9, 0.9), rect(3, 12.5, 18, 7, 2.2)),
    dot=(circ(7, 16, 0.8), circ(9.6, 16, 0.8), circ(12.2, 16, 0.8)),
    line="M15 16H18",
)
# NAS: a tower holding a column of drive bays.
NETWORK_NAS = g(
    fill=rect(5.5, 3, 13, 18, 2.2),
    line=(rect(8, 5.5, 8, 3.5, 0.8), rect(8, 10.5, 8, 3.5, 0.8)),
    dot=(circ(9.5, 17.8, 0.8), circ(12, 17.8, 0.8)),
)

# --- Security -------------------------------------------------------------
# Security key: a fob with its plug and a touch pad that lights up.
SECURITY_KEY = g(
    fill=(rect(3, 7, 13, 10, 3), rect(16, 9.5, 4.5, 5, 0.8)),
    line=circ(8.5, 12, 2.4),
    dot=circ(19.3, 12, 0.6),
)
# Fingerprint reader: a square sensor carrying ridge arcs.
FINGERPRINT = g(
    fill=rect(3.5, 3.5, 17, 17, 3.5),
    line=(
        arc(12, 13, 2.2, 180, 360),
        arc(12, 13, 4.4, 160, 380),
        "M9.8 13V15.5",
        "M14.2 13V16.5",
        arc(12, 13, 6.6, 190, 350),
    ),
    small=g(
        fill=rect(3.5, 3.5, 17, 17, 3.5),
        line=(arc(12, 13, 2.5, 180, 360), arc(12, 13, 5.5, 180, 360), "M9.5 13V16M14.5 13V16"),
    ),
)

# --- Displays, docks and boards --------------------------------------------
# External display: a second screen standing behind the first.
DISPLAY_EXTERNAL = g(
    fill=(
        "M9 8V5.3C9 4.3 9.8 3.5 10.8 3.5H19.2C20.2 3.5 21 4.3 21 5.3V11.2C21 12.2 20.2 13 19.2 13H16.5V8Z",
        rect(3, 8, 13.5, 9, 2),
        "M8.5 17H11L11.7 19.3H7.8Z",
        rect(6.3, 19.3, 7, 1.4, 0.7),
    ),
)
# USB-C dock: a low slab with a row of ports, fed by one cable.
DOCK_USBC = g(
    fill=(rect(3, 10, 18, 7, 2.2), rect(16, 3.5, 4, 3.5, 1)),
    line=(rect(5.5, 12.5, 3, 2, 0.3), rect(10, 12.5, 3, 2, 0.3), rect(14.5, 12.8, 4, 1.4, 0.7), "M18 7V10"),
)
# NVMe: the slim M.2 stick, gold fingers at one end and a screw notch at the other.
DRIVE_NVME = g(
    fill="M3 9H19.3A1.7 1.7 0 0 1 21 10.7V13.3A1.7 1.7 0 0 1 19.3 15H3Z",
    line=(rect(7, 10.5, 3.5, 3, 0.5), rect(12, 10.5, 3.5, 3, 0.5), "M4.5 10.5V13.5"),
    dot=circ(19.2, 12, 0.8),
    small=g(fill="M3 8.5H19.3A1.7 1.7 0 0 1 21 10.2V13.8A1.7 1.7 0 0 1 19.3 15.5H3Z", line=rect(8, 10.5, 6, 3, 0.5)),
)
# Graphics card: a long board with its fan and bracket.
VIDEO_CARD = g(
    fill=(rect(3, 4.5, 2.5, 15, 0.8), rect(5.5, 6, 15.5, 12.5, 2), rect(7, 18.5, 8, 2, 0.5)),
    line=(circ(13.2, 12.2, 4), circ(13.2, 12.2, 1.2)),
    small=g(fill=(rect(3, 4.5, 2.5, 15, 0.8), rect(5.5, 6, 15.5, 12.5, 2)), line=circ(13.2, 12.2, 3.8)),
)

# --- Wearables -------------------------------------------------------------
EARBUDS = g(
    fill=(
        rect(6.2, 12.5, 2.6, 7.5, 1.3),
        circ(7.5, 8.5, 4),
        rect(15.2, 12.5, 2.6, 7.5, 1.3),
        circ(16.5, 8.5, 4),
    ),
    dot=(circ(6.6, 8, 1.2), circ(17.4, 8, 1.2)),
)
WATCH = g(
    fill=(rect(8.5, 2.5, 7, 3.5, 0.8), rect(6, 6, 12, 12, 3), rect(8.5, 18, 7, 3.5, 0.8)),
    line="M12 9V12L14 13.5",
    dot=circ(18.6, 12, 0.8),
)
