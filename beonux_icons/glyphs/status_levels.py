"""Level families built on the canonical Symbols (``core.SYM``).

Battery, wireless, cellular, volume and microphone levels never redraw
their master: they reuse its exact paths, ghost (dash) the inactive
parts, and add the shared badges from ``status_marks``.
"""

from __future__ import annotations

import math

from .base import Glyph, arc, circ, drawn, held, merge, rect
from .core import SYM
from .status_geom import dashed, dashes, split, xglyph
from .status_marks import badge, slash

# --- battery ------------------------------------------------------------
_BAT = SYM["battery"]
_BAT_SHELL = drawn(fill=_BAT.fill, line=_BAT.line)
_BAR_X, _BAR_Y, _BAR_W, _BAR_H = 5.6, 10.1, 10.8, 3.8  # the core fill bar, at 100%


def battery(level: int, state: str = "") -> Glyph:
    """Core battery with a fill bar of level % (0..100); state: '', charging, charged."""
    w = _BAR_W * level / 100
    bar = drawn(dot=rect(_BAR_X, _BAR_Y, w, _BAR_H, 1)) if w > 0 else drawn()
    art = merge(_BAT_SHELL, bar)
    if state == "charging":
        return badge(art, "bolt")
    if state == "charged":
        return badge(art, "check")
    return art


BATTERY_MISSING = drawn(line=(*dashed(_BAT.fill[0], 6), *_BAT.line))


# --- wireless -------------------------------------------------------------
_WIFI = SYM["network-wireless"]
_ARC_OUT, _ARC_MID, _ARC_IN = _WIFI.line
_WIFI_DOT = _WIFI.dot
WIFI_LEVELS = ("none", "weak", "ok", "good", "excellent")


def _arcs(lit: int) -> tuple[str, ...]:
    """The three core arcs, inner first; the first `lit` solid, the rest ghosted."""
    out: list[str] = []
    for i, d in enumerate((_ARC_IN, _ARC_MID, _ARC_OUT)):
        out += [d] if i < lit else list(dashes(d, 2, 0.3))
    return tuple(out)


def wireless(level: str, secure: bool = False) -> Glyph:
    """Wi-Fi signal: none (all ghost), weak (dot), ok, good, excellent (the core Symbol)."""
    i = WIFI_LEVELS.index(level)
    art = drawn(line=_arcs(max(0, i - 1)), dot=_WIFI_DOT if i else ())
    return badge(art, "lock", pad=1.8) if secure else art


def wireless_state(state: str) -> Glyph:
    """Wireless states: acquiring, no-route, offline, encrypted, connected."""
    if state == "acquiring":
        return badge(wireless("none"), "ellipsis")
    if state == "no-route":
        return badge(SYM["network-wireless"], "alert")
    if state == "offline":
        return slash(SYM["network-wireless"])
    if state == "encrypted":
        return badge(SYM["network-wireless"], "lock")
    return SYM["network-wireless"]


def _broadcast(cx: float, cy: float, radii: tuple[float, ...], spread: float = 34) -> tuple[str, ...]:
    out: list[str] = []
    for r in radii:
        out += [arc(cx, cy, r, 180 - spread, 180 + spread), arc(cx, cy, r, -spread, spread)]
    return tuple(out)


HOTSPOT = drawn(line=_broadcast(12, 12, (4, 7.5)), dot=circ(12, 12, 1.2))


# --- cellular -------------------------------------------------------------
_BARS = ((6, 15.5), (10, 12.5), (14, 9), (18, 5))  # x, top; all stand on y 19.5


def cellular(lit: int) -> Glyph:
    """Four rising bars; unlit bars are ghosted down to a pip."""
    line = tuple(f"M{x} 19.5V{top}" for x, top in _BARS[:lit])
    dots = tuple(circ(x, 19.5, 0.95) for x, _ in _BARS[lit:])
    return drawn(line=line, dot=dots)


def cellular_state(state: str) -> Glyph:
    """Cellular states: acquiring, no-route, offline, connected."""
    if state == "acquiring":
        return xglyph(generation(0), 1, 0, 3.5)  # the mast broadcasting, no service yet
    if state == "no-route":
        return badge(cellular(4), "alert")
    if state == "offline":
        return slash(cellular(4))
    return cellular(4)


TOWER = drawn(
    line=(*_broadcast(12, 7, (3, 5.5), 30), "M12 9.5V20.5", "M8.5 20.5L12 9.5L15.5 20.5", "M10.1 15.5H13.9"),
    dot=circ(12, 7, 1.1),
)


def generation(n: int) -> Glyph:
    """Mobile technology without letters: the mast's top, plus n generation pips."""
    pips = tuple(circ(12 + (i - (n - 1) / 2) * 3.6, 18.5, 1.25) for i in range(n))
    return drawn(line=(*_broadcast(12, 8.5, (3, 5.5), 30), "M12 11V14"), dot=(circ(12, 8.5, 1.1), *pips))


# --- volume and microphone -----------------------------------------------
_VOL = SYM["audio-volume"]
_WAVE_IN, _WAVE_OUT = _VOL.line
VOLUME_LEVELS = ("muted", "low", "medium", "high")


def volume(level: str) -> Glyph:
    """Core speaker; waves solid by level, ghosted otherwise; muted shows a cross."""
    if level == "muted":
        return drawn(fill=_VOL.fill, line=("M16.2 10L20.2 14", "M20.2 10L16.2 14"))
    lit = VOLUME_LEVELS.index(level) - 1
    waves = [(_WAVE_IN, 2), (_WAVE_OUT, 3)]
    line: list[str] = []
    for i, (d, n) in enumerate(waves):
        line += [d] if i < lit else list(dashes(d, n, 0.24))
    return drawn(fill=_VOL.fill, line=tuple(line))


_MIC = SYM["microphone"]
_MIC_FILL = {"high": 6.5, "medium": 4.2, "low": 1.8}


def microphone(level: str) -> Glyph:
    """Core microphone with a level bar inside the capsule; muted is struck through."""
    if level == "muted":
        return slash(_MIC)
    h = _MIC_FILL[level]
    return held(merge(_MIC, drawn(dot=rect(10.9, 11.6 - h, 2.2, h, 1.1))))  # symmetric at 24 px, as the microphone


# --- animations -------------------------------------------------------------
def _sweep(d: str, f: float, gap: float = 0.15) -> tuple[str, ...]:
    """An arc lit from its apex outward by fraction f; the rest stays ghosted."""
    if f >= 1:
        return (d,)
    a, b = 0.5 - f / 2, 0.5 + f / 2
    lit = (split(d, a, b),) if f > 0 else ()
    lo, hi = a - gap, b + gap
    rest = tuple(split(d, t0, t1) for t0, t1 in ((0, lo), (hi, 1)) if t1 - t0 > 0.04)
    return lit + rest


def connecting(frame: int, frames: int = 11) -> Glyph:
    """Wi-Fi connecting, frame 1..frames: the arcs light in turn, inner to outer."""
    s = 3 * frame / frames
    line: list[str] = []
    for i, d in enumerate((_ARC_IN, _ARC_MID, _ARC_OUT)):
        line += _sweep(d, min(1.0, max(0.0, s - i)))
    return drawn(line=tuple(line), dot=_WIFI_DOT)


def spinner(phase: int = 0, n: int = 8) -> Glyph:
    """process-working: a ring of dots that grow toward the head."""
    dots = []
    for i in range(n):
        t = math.radians(-90 + 360 * (i + phase) / n)
        dots.append(circ(12 + 7 * math.cos(t), 12 + 7 * math.sin(t), 0.8 + 0.6 * i / (n - 1)))
    return drawn(dot=tuple(dots))
