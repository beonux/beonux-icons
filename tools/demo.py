"""Render the README demo: someone using beonux, drawn frame by frame from the built themes.

Usage: .venv/bin/python -m tools.demo <themes-dir> <out-dir> --wallpaper-light W --wallpaper-dark W

The story, in Dusk then Porcelain: the launcher opens and finds Files; Files
opens on the niri strip; Terminal and Settings open from the dock, the strip
scrolling to keep the focused column in view; the control centre drops from
the bar and its Dark tile switches the desktop to Porcelain; the overview zooms
out to the whole strip.

A frame is one `State`: plain numbers and names, nothing drawn. `Story` builds
the list of states, moving the numeric fields on the Design Guidelines' own
springs (Motion: damping ratio, stiffness) at 25 frames a second and holding
still frames for their delay. `compose` turns a state into one SVG. The out
directory gets frame-NNN.svg and frames.txt, one "file delay" line per frame
(delay in hundredths of a second), which `make demo` hands to rsvg-convert
and magick.
"""

from __future__ import annotations

import argparse
import base64
import math
from dataclasses import dataclass, replace
from pathlib import Path

from tools import apps, panels, shell
from tools.context import MIME, Icons

STEP = 40  # ms per frame while something moves: 25 fps
# Springs from the Design Guidelines 0.0.4, Motion: (damping ratio, stiffness).
WINDOW_OPEN = (0.86, 720)
SCROLL = (1.0, 900)
PANEL = (0.9, 800)
OVERVIEW = (1.0, 900)
HOVER = (0.8, 600)
POINTER = (1.0, 260)  # the hand moving the pointer: slower, no overshoot
WIDTH = {"yazi": 0.5, "kitty": 1 / 3, "beonux-ctl": 0.5}  # niri column presets


@dataclass(frozen=True)
class State:
    """Everything one frame shows."""

    theme: str = "dark"
    wins: tuple[str, ...] = ()
    grow: float = 1.0  # open spring of the newest window
    scroll: float = 0.0  # strip offset, px
    launcher: float = 0.0
    query: str = ""
    cc: float = 0.0
    overview: float = 0.0
    x: float = 640.0  # pointer
    y: float = 420.0
    press: float = 0.0
    hover: str = ""
    lift: float = 0.0
    keys: str = ""
    delay: int = 4  # hundredths of a second this frame stays


def spring(t: float, zeta: float, k: float) -> float:
    """Unit step response of a spring with unit mass, at `t` seconds."""
    w = math.sqrt(k)
    if zeta >= 1:
        return 1 - math.exp(-w * t) * (1 + w * t)
    wd = w * math.sqrt(1 - zeta * zeta)
    return 1 - math.exp(-zeta * w * t) * (math.cos(wd * t) + zeta * w / wd * math.sin(wd * t))


class Story:
    """A list of states, built step by step."""

    def __init__(self) -> None:
        """Start on the empty Dusk desktop."""
        self.now = State()
        self.frames: list[State] = []

    def hold(self, ms: int, **change: object) -> None:
        """Change names at once and keep the frame still for `ms`."""
        self.now = replace(self.now, **change)
        self.frames.append(replace(self.now, delay=max(2, ms // 10)))

    def move(self, ms: int, curve: tuple[float, float], **change: object) -> None:
        """Move numeric fields to their new values on `curve`; other fields change at the start."""
        start = self.now
        numeric = {k: v for k, v in change.items() if isinstance(v, float)}
        self.now = replace(start, **{k: v for k, v in change.items() if k not in numeric})
        for i in range(1, ms // STEP + 1):
            f = spring(i * STEP / 1000, *curve)
            step = {k: getattr(start, k) + (v - getattr(start, k)) * f for k, v in numeric.items()}
            self.frames.append(replace(self.now, **step, delay=STEP // 10))
        self.now = replace(self.now, **numeric)

    def point(self, at: tuple[float, float], hover: str = "") -> None:
        """Move the pointer to `at`, lifting the dock icon under it."""
        self.move(440, POINTER, x=float(at[0]), y=float(at[1]))
        if hover:
            self.move(200, HOVER, hover=hover, lift=1.0)

    def click(self) -> None:
        """Press and release."""
        self.move(80, PANEL, press=1.0)
        self.move(80, PANEL, press=0.0)


def story() -> list[State]:
    """The demo, about sixteen seconds."""
    s = Story()
    s.hold(1200)
    s.hold(200, keys="Super")
    s.move(280, PANEL, launcher=1.0)
    s.hold(900)
    s.hold(260, query="f", keys="F")
    s.hold(1100, query="fi", keys="I")
    s.hold(120, keys="Enter")
    s.move(160, PANEL, launcher=0.0)
    s.now = replace(s.now, wins=("yazi",), grow=0.0, query="", keys="")
    s.move(360, WINDOW_OPEN, grow=1.0)
    s.hold(1400)
    _open_from_dock(s, "kitty", 0.0)
    s.hold(1200)
    _open_from_dock(s, "beonux-ctl", _scroll_for(("yazi", "kitty", "beonux-ctl")))
    s.hold(1800)
    s.point((shell.STATUS_X + 30, shell.BAR_Y + 16))
    s.click()
    s.move(280, PANEL, cc=1.0)
    s.hold(700)
    s.point(panels.dark_tile_centre())
    s.click()
    s.hold(1500, theme="light")
    s.hold(150, keys="Esc")
    s.move(200, PANEL, cc=0.0, keys="")
    s.hold(500)
    s.hold(150, keys="Super Tab")
    s.move(320, OVERVIEW, overview=1.0)
    s.hold(2000, keys="")
    s.move(320, OVERVIEW, overview=0.0)
    s.hold(1000)
    return s.frames


def _open_from_dock(s: Story, app: str, scroll: float) -> None:
    s.point(shell.dock_icon_centre(app), hover=app)
    s.click()
    s.now = replace(s.now, wins=(*s.now.wins, app), grow=0.0)
    s.move(360, WINDOW_OPEN, grow=1.0, scroll=scroll)
    s.move(200, HOVER, lift=0.0, hover="")


def _columns(wins: tuple[str, ...], scroll: float) -> list[tuple[str, float, float]]:
    """(app, x, width) for each column on the strip."""
    out, x = [], shell.GAP + scroll
    for app in wins:
        w = round(WIDTH[app] * (shell.W - shell.GAP) - shell.GAP)
        out.append((app, x, w))
        x += w + shell.GAP
    return out


def _scroll_for(wins: tuple[str, ...]) -> float:
    """The offset that brings the last column fully into view."""
    _, x, w = _columns(wins, 0.0)[-1]
    return float(min(0, shell.W - shell.GAP - (x + w)))


def _windows(p: shell.Paint, st: State, root: Path) -> str:
    parts = []
    h = shell.BOTTOM - shell.TOP
    for i, (app, x, w) in enumerate(_columns(st.wins, st.scroll)):
        box = (x, shell.TOP, w, h)
        body = {"yazi": apps.files, "kitty": apps.terminal}.get(app)
        inner = body(p, box) if body else apps.settings(p, box, root)
        win = apps.frame(p, box, i == len(st.wins) - 1, inner)
        if i == len(st.wins) - 1 and st.grow < 1:
            win = _growing(win, box, st.grow)
        parts.append(win)
    return "".join(parts)


def _growing(svg: str, box: tuple[float, float, float, float], grow: float) -> str:
    x, y, w, h = box
    s = 0.92 + 0.08 * grow
    ox, oy = x + w / 2, y + h / 2
    alpha = max(0.0, min(1.0, grow / 0.5))
    return f'<g opacity="{alpha:.3f}" transform="translate({ox} {oy}) scale({s:.4f}) translate({-ox} {-oy})">{svg}</g>'


def _world(p: shell.Paint, st: State, wallpaper: str, root: Path) -> str:
    """The wallpaper and the strip; the overview zooms out over the whole strip and an empty workspace."""
    t = p.tokens
    back = f'<image href="data:{wallpaper}" width="{shell.W}" height="{shell.H}" preserveAspectRatio="xMidYMid slice"/>'
    windows = _windows(p, st, root)
    if st.overview <= 0:
        return f'<g id="world">{back}{windows}</g>'
    s = 1 - 0.42 * st.overview
    ox, oy = shell.W / 2, shell.H * 0.42
    below = (
        f'<g transform="translate(0 {shell.H + 40})"><clipPath id="ws2"><rect width="{shell.W}" height="{shell.H}" '
        f'rx="24"/></clipPath><g clip-path="url(#ws2)" opacity="0.75">{back}</g></g>'
    )
    return (
        f'<g id="world"><rect width="{shell.W}" height="{shell.H}" fill="{t["page"]}"/>'
        f'<g transform="translate({ox} {oy}) scale({s:.4f}) translate({-ox} {-oy})">'
        f'<clipPath id="ws1"><rect width="{shell.W}" height="{shell.H}" rx="{24 * st.overview:.1f}"/></clipPath>'
        f'<g clip-path="url(#ws1)">{back}</g>{windows}{below}</g></g>'
    )


def compose(st: State, root: Path, wallpapers: dict[str, str]) -> str:
    """One frame as an SVG document."""
    p = shell.Paint(Icons(root, st.theme), st.theme)
    body = (
        _world(p, st, wallpapers[st.theme], root)
        + shell.bar(p, 1, "Fri 10:42")
        + shell.dock(p, set(st.wins), st.hover, st.lift)
        + panels.launcher(p, st.launcher, st.query)
        + panels.control_centre(p, st.cc, st.theme == "dark")
        + shell.keys(p, st.keys)
        + shell.cursor((st.x, st.y), st.press)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {shell.W} {shell.H}" width="{shell.W}" height="{shell.H}">{body}</svg>\n'
    )


def _data_address(path: Path) -> str:
    return f"{MIME[path.suffix.lower()]};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> None:
    """Write the frames and frames.txt."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("themes", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--wallpaper-light", type=Path, required=True)
    ap.add_argument("--wallpaper-dark", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    wallpapers = {"light": _data_address(args.wallpaper_light), "dark": _data_address(args.wallpaper_dark)}
    lines = []
    for i, st in enumerate(story()):
        name = f"frame-{i:03d}.svg"
        (args.out / name).write_text(compose(st, args.themes, wallpapers), encoding="utf-8")
        lines.append(f"{name} {st.delay}")
    (args.out / "frames.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(lines)} frames, {sum(int(x.split()[1]) for x in lines) / 100:.1f} s")


if __name__ == "__main__":
    main()
