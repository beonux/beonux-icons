"""Smoke-test a built theme in real GTK 3: lookups and symbolic recolouring.

Usage: /usr/bin/python3 tools/gtk_check.py <themes-dir> <theme-name>

Checks that names resolve, that a plain symbolic takes the foreground colour,
and that a status symbolic (class="error") takes the error colour instead.
"""

import sys

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gtk  # noqa: E402 - gi.require_version must run first

LOOKUPS = [
    ("battery-symbolic", 16),
    ("edit-copy", 24),
    ("folder-home", 48),
    ("folder-home", 16),
    ("kitty", 128),
    ("text-x-python", 64),
    ("org.gnome.Calculator", 48),
    ("go-next-rtl", 16),
    ("system-file-manager", 48),
    ("network-vpn", 48),
    ("preferences-system-network", 32),
    ("emblem-default", 16),
    ("start-here", 48),
    ("distributor-logo", 24),
    ("start-here-symbolic", 16),
]
PLAIN = ("edit-copy-symbolic", "start-here-symbolic")  # must take the fg colour, nothing else
BRIGHT, DIM, OPAQUE = 200, 60, 128
RED, BLUE = "#ff0000", "#0000ff"


def _rgba(spec: str) -> Gdk.RGBA:
    colour = Gdk.RGBA()
    colour.parse(spec)
    return colour


def _counts(theme: Gtk.IconTheme, name: str) -> tuple[int, int, int]:
    """(red, blue, other opaque) pixels with fg blue and the error colour red."""
    pixbuf, _ = theme.lookup_icon(name, 16, 0).load_symbolic(_rgba(BLUE), None, None, _rgba(RED))
    px, n = pixbuf.get_pixels(), pixbuf.get_n_channels()
    red = blue = other = 0
    for i in range(0, len(px), n):
        if px[i + 3] <= OPAQUE:
            continue
        if px[i] > BRIGHT and px[i + 2] < DIM:
            red += 1
        elif px[i + 2] > BRIGHT and px[i] < DIM:
            blue += 1
        else:
            other += 1
    return red, blue, other


def _lookups(theme: Gtk.IconTheme) -> bool:
    """Print where each name resolves; True when every one does."""
    found = True
    for name, size in LOOKUPS:
        info = theme.lookup_icon(name, size, 0)
        print(f"{name:28} {size:4} {info.get_filename() if info else 'MISSING'}")
        found &= info is not None
    return found


def _plain(theme: Gtk.IconTheme, name: str) -> bool:
    """A plain symbolic takes the fg colour and nothing else."""
    red, blue, other = _counts(theme, name)
    ok = blue > 0 and red == 0 and other == 0
    print(f"{name}: {blue} fg px, {red} error px, {other} other px -> {'ok' if ok else 'FAIL'}")
    return ok


def _status(theme: Gtk.IconTheme) -> bool:
    """A symbolic with the error class takes the error colour."""
    red, blue, other = _counts(theme, "dialog-error-symbolic")
    ok = red > 0 and other == 0
    print(f"error symbolic: {red} error px, {blue} fg px, {other} other px -> {'ok' if ok else 'FAIL'}")
    return ok


def main() -> int:
    """Print each lookup and the recolour checks; nonzero exit on any failure."""
    theme = Gtk.IconTheme.new()
    theme.set_search_path([sys.argv[1]])
    theme.set_custom_theme(sys.argv[2])
    results = [_lookups(theme), *(_plain(theme, name) for name in PLAIN), _status(theme)]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
