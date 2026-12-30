"""Canonical glyphs, copied from the beonux Design System assets.

These are the masters every other glyph is weighed against (the shield
sets the visual weight). Do not redraw them here: change the Design
System first.
"""

from .base import circ, drawn, held, poly, rect

__all__ = ["drawn"]

# --- Ceramic app glyphs (Icons group) ---------------------------------
TERMINAL = drawn(line=(poly(5.5, 8, 10.5, 12, 5.5, 16), "M12.5 16H18.5"))
SETTINGS = drawn(
    fill=(
        "M10.23 5.64L10.6 3.72L13.4 3.72L13.77 5.64L16.62 7.28L18.47 6.65L19.87 9.07L18.39 10.36"
        "L18.39 13.64L19.87 14.93L18.47 17.35L16.62 16.72L13.77 18.36L13.4 20.28L10.6 20.28L10.23 18.36"
        "L7.38 16.72L5.53 17.35L4.13 14.93L5.61 13.64L5.61 10.36L4.13 9.07L5.53 6.65L7.38 7.28Z"
    ),
    line=circ(12, 12, 2.8),
    # 24/16 px: an open ring with six teeth and a small hub (no glaze: it clots).
    small=drawn(
        line=(
            circ(12, 12, 5.6),
            "M12 3.4V6.4M12 17.6V20.6M4.5 7.7L7.1 9.2M16.9 14.8L19.5 16.3M4.5 16.3L7.1 14.8M16.9 9.2L19.5 7.7",
            circ(12, 12, 1.9),
        ),
    ),
)
HARDWARE = drawn(
    fill=rect(6.5, 6.5, 11, 11, 2.2),
    line=(
        rect(9.8, 9.8, 4.4, 4.4, 0.8),
        "M9 3.6V6.5M12 3.6V6.5M15 3.6V6.5M9 17.5V20.4M12 17.5V20.4M15 17.5V20.4"
        "M3.6 9H6.5M3.6 12H6.5M3.6 15H6.5M17.5 9H20.4M17.5 12H20.4M17.5 15H20.4",
    ),
    small=drawn(fill=rect(6.5, 6.5, 11, 11, 2.2), line="M9.5 3.6V6.5M14.5 3.6V6.5M9.5 17.5V20.4M14.5 17.5V20.4"),
)
APPS = drawn(
    fill=(
        rect(4.5, 4.5, 6, 6, 1.6),
        rect(13.5, 4.5, 6, 6, 1.6),
        rect(4.5, 13.5, 6, 6, 1.6),
        rect(13.5, 13.5, 6, 6, 1.6),
    )
)
POWER = drawn(line=("M4.5 15.5A7.8 7.8 0 1 1 19.5 15.5", "M12 14.5L16.2 9.8", circ(12, 14.5, 1.4)))
SECURITY = drawn(
    fill="M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z",
    line=poly(9.2, 12.2, 11.2, 14.2, 15.2, 9.8),
)
UPDATES = drawn(
    fill=poly(12, 4.5, 19.5, 8.2, 12, 11.9, 4.5, 8.2, closed=True),
    line=(poly(4.5, 12.2, 12, 15.9, 19.5, 12.2), poly(4.5, 16.2, 12, 19.9, 19.5, 16.2)),
    # 24/16 px: two layers, more space between them.
    small=drawn(
        fill=poly(12, 4.5, 19.5, 8.6, 12, 12.7, 4.5, 8.6, closed=True), line=poly(4.5, 14.6, 12, 18.7, 19.5, 14.6)
    ),
)
FILES = drawn(
    fill=rect(3.5, 4.5, 17, 15, 2.5),
    line=("M9.5 4.5V19.5", "M12.5 9H17.5", "M12.5 12.5H17.5", "M12.5 16H15.5"),
)
EDITOR = drawn(
    line=(poly(8.5, 7, 4.5, 12, 8.5, 17), poly(15.5, 7, 19.5, 12, 15.5, 17), "M12 6.5V17.5"),
    # 24/16 px: the cursor bar goes; wider brackets keep the `< >` at 16 px.
    small=drawn(line=(poly(9.5, 6, 3.8, 12, 9.5, 18), poly(14.5, 6, 20.2, 12, 14.5, 18))),
)
DOTFILES = drawn(
    fill="M6.5 4H13.8L18 8.2V18.8C18 19.5 17.5 20 16.8 20H6.5C5.8 20 5.3 19.5 5.3 18.8V5.2C5.3 4.5 5.8 4 6.5 4Z",
    line=(poly(13.8, 4, 13.8, 8.2, 18, 8.2), "M8.5 14C9.3 12.6 10.6 12.6 11.7 13.8C12.8 15 14.1 15 14.9 13.6"),
    # 24/16 px: the fold goes; a larger tilde carries the meaning.
    small=drawn(
        fill=rect(5, 3.8, 14, 16.4, 2),
        line="M7.6 12.6C8.8 10.6 10.6 10.6 12 12.2C13.4 13.8 15.2 13.8 16.4 11.8",
    ),
)

# --- Folder emboss glyphs (Folders group), drawn at folder scale -------
FOLDER_HOME = drawn(line="M9 15.5V12.2L12 9.8L15 12.2V15.5Z")
FOLDER_CODE = drawn(line="M10.2 10.6L8.4 12.6L10.2 14.6M13.8 10.6L15.6 12.6L13.8 14.6")
FOLDER_DOCUMENTS = drawn(line="M9.5 10.5H14.5M9.5 12.8H14.5M9.5 15.1H12.5")
FOLDER_DOWNLOADS = drawn(line="M12 9.6V15M9.6 12.8L12 15.2L14.4 12.8")
FOLDER_MUSIC = drawn(line=("M11 14.6V10L14.6 9.2V13.8", circ(10.1, 14.6, 0.9), circ(13.7, 13.8, 0.9)))
FOLDER_PICTURES = drawn(line=("M8.8 15.2L11 12.6L12.6 14.2L13.6 13.2L15.2 15.2Z", circ(14.2, 10.9, 0.9)))

# --- Symbols (Symbols group) -------------------------------------------
SYM = {
    "network-wireless": drawn(
        line=("M4 9.5C8.5 5.5 15.5 5.5 20 9.5", "M7 12.8C9.8 10.2 14.2 10.2 17 12.8", "M10 16C11.2 15 12.8 15 14 16"),
        dot=circ(12, 18.6, 0.9),
    ),
    "bluetooth": drawn(line=poly(7.5, 8, 16.5, 16, 12, 20, 12, 4, 16.5, 8, 7.5, 16)),
    "audio-volume": drawn(
        fill=poly(4.5, 9.5, 8.5, 9.5, 13, 5.5, 13, 18.5, 8.5, 14.5, 4.5, 14.5, closed=True),
        line=("M16.2 9.2C17.6 10.7 17.6 13.3 16.2 14.8", "M18.6 7C21.1 9.8 21.1 14.2 18.6 17"),
    ),
    "power-mode": drawn(line=("M4.5 15.5A7.8 7.8 0 1 1 19.5 15.5", "M12 14.5L16.2 9.8", circ(12, 14.5, 1.2))),
    "appearance": drawn(fill=circ(12, 12, 7.5), dot="M12 4.5A7.5 7.5 0 0 1 12 19.5Z"),
    "brightness": drawn(
        fill=circ(12, 12, 3.6),
        line="M12 3.8V5.6M12 18.4V20.2M3.8 12H5.6M18.4 12H20.2M6.2 6.2L7.5 7.5M16.5 16.5L17.8 17.8M17.8 6.2L16.5 7.5M7.5 16.5L6.2 17.8",
    ),
    "battery": drawn(fill=rect(3.5, 8, 15, 8, 2.2), line="M20.5 10.6V13.4", dot=rect(5.6, 10.1, 8, 3.8, 1)),
    "lock": drawn(fill=rect(5.5, 10.5, 13, 9, 2.2), line="M8.5 10.5V8A3.5 3.5 0 0 1 15.5 8V10.5"),
    "security-alert": drawn(
        fill="M12 3.5L18.5 6.2V11.6C18.5 15.7 15.7 19 12 20.5C8.3 19 5.5 15.7 5.5 11.6V6.2Z",
        line="M12 8.8V13",
        dot=circ(12, 15.8, 0.8),
    ),
    "software-update": UPDATES,
    "settings": SETTINGS,
    "search": drawn(fill=circ(10.5, 10.5, 5.5), line="M14.6 14.6L19 19"),
    "notification": drawn(
        fill="M7 16.5V11A5 5 0 0 1 17 11V16.5L18.5 18H5.5Z", line="M10.5 20.2A1.8 1.8 0 0 0 13.5 20.2"
    ),
    "network-wired": drawn(
        fill=(rect(9, 3.5, 6, 5, 1.2), rect(3.5, 15.5, 6, 5, 1.2), rect(14.5, 15.5, 6, 5, 1.2)),
        line="M12 8.5V12M6.5 15.5V12H17.5V15.5",
    ),
    # held: at 24 px its axis stem stays on x=12, so the capsule and cradle stay symmetric
    "microphone": held(drawn(fill=rect(9.5, 3.5, 5, 10, 2.5), line=("M6.5 11A5.5 5.5 0 0 0 17.5 11", "M12 16.5V20"))),
    "window-close": drawn(line=("M7 7L17 17", "M17 7L7 17")),
}

# --- Folder symbolics (beonux repo `scripts/generate-icons.py`, the shipped
# 16/24 symbolic set): full-size drawings for `folder*-symbolic`, because
# the folder emboss glyphs are drawn at folder scale.
FOLDER_OUTLINE = drawn(
    fill="M3.5 7.5C3.5 6.4 4.4 5.5 5.5 5.5H9.2L11 7.5H18.5C19.6 7.5 20.5 8.4 20.5 9.5V17.5"
    "C20.5 18.6 19.6 19.5 18.5 19.5H5.5C4.4 19.5 3.5 18.6 3.5 17.5Z"
)
FOLDER_OPEN_OUTLINE = drawn(
    fill="M3.5 17.5V7.5C3.5 6.4 4.4 5.5 5.5 5.5H9.2L11 7.5H17C18.1 7.5 19 8.4 19 9.5V10.5",
    line="M3.5 17.5L5.6 11.8C5.9 11 6.6 10.5 7.4 10.5H19.6C20.6 10.5 21.3 11.5 21 12.4L19.4 18.1C19.2 18.9 18.4 19.5 17.6 19.5H5.4C4.4 19.5 3.6 18.6 3.5 17.5Z",
)
SYM_FOLDER = {
    "folder": FOLDER_OUTLINE,
    "folder-home": drawn(
        line=("M4.5 11L12 4.5L19.5 11", "M6.5 9.8V18.5C6.5 19.1 7 19.5 7.5 19.5H16.5C17 19.5 17.5 19.1 17.5 18.5V9.8")
    ),
    "folder-code": drawn(
        line=(poly(8.5, 8, 4.5, 12, 8.5, 16), poly(15.5, 8, 19.5, 12, 15.5, 16), "M13.5 6.5L10.5 17.5")
    ),
    "folder-documents": drawn(
        fill="M6.5 4H13.5L17.5 8V19C17.5 19.6 17 20 16.5 20H6.5C5.9 20 5.5 19.6 5.5 19V5C5.5 4.4 5.9 4 6.5 4Z",
        line=(poly(13.5, 4, 13.5, 8, 17.5, 8), "M8.5 12H14.5", "M8.5 15.5H13"),
    ),
    "folder-download": drawn(
        line=(
            "M12 4.5V15.5",
            poly(7.8, 11.5, 12, 15.7, 16.2, 11.5),
            "M5 17.5V18.5C5 19.1 5.4 19.5 6 19.5H18C18.6 19.5 19 19.1 19 18.5V17.5",
        )
    ),
    "folder-music": drawn(line="M9 16.5V7.5L18 6V15", fill=(circ(7, 16.5, 2), circ(16, 15, 2))),
    "folder-pictures": drawn(
        fill=rect(3.5, 5, 17, 14, 2), line=poly(4.5, 17, 9.5, 12, 13, 15, 15.5, 13, 19.5, 17), dot=circ(8.5, 9.5, 1.4)
    ),
}
