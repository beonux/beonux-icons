"""Write one SVG contact sheet of every catalogued icon.

Usage: .venv/bin/python -m tools.svgsheet out.svg [--size 48] [--theme light|dark] [--areas ...]

Each icon is its real generated SVG, nested with ids made unique, under a
context heading. Areas that fail to load are listed and skipped.
"""

from __future__ import annotations

import argparse
import importlib
import re

from beonux_icons import build, render
from beonux_icons.catalog import AREAS, Registry, _add_entries
from beonux_icons.catalog.spec import Icon

COLS = 12
CELL_W, LABEL_H, HEAD_H, PAD = 104, 26, 44, 24
LABEL_MAX = 17
# (ink, muted, ground) per theme: the Design System's text and card tokens.
INKS = {"light": ("#2A2320", "#695C53", "#F2ECE3"), "dark": ("#F1F0F8", "#A9A7C0", "#16172A")}
ID = re.compile(r'id="([^"]+)"')


def _variants(theme: str) -> list[build.Variant]:
    """The variant chain a theme resolves through (Beonux-Dark, then Beonux)."""
    by_name = {v.name: v for v in build.variants()}
    return [by_name["Beonux-Dark"], by_name["Beonux"]] if theme == "dark" else [by_name["Beonux"]]


def _full(icon: Icon, size: int, theme: str) -> str:
    for v in _variants(theme):
        if icon.kind in v.kinds and (full := build._full_renderer(icon, v)) is not None:
            return full(size, False)
    return render.symbolic(icon.symbolic_glyph, size, icon.title).replace("currentColor", INKS[theme][0])


def _nest(svg: str, prefix: str, x: float, y: float) -> str:
    for old in set(ID.findall(svg)):
        svg = (
            svg.replace(f'id="{old}"', f'id="{prefix}{old}"')
            .replace(f"url(#{old})", f"url(#{prefix}{old})")
            .replace(f'href="#{old}"', f'href="#{prefix}{old}"')
        )
    return (
        svg.replace("<svg ", f'<svg x="{x}" y="{y}" ', 1)
        .replace('xmlns="http://www.w3.org/2000/svg" ', "")
        .replace(render.XLINK_NS + " ", "")
    )


def _label(text: str, x: float, y: float, muted: str) -> str:
    text = text if len(text) <= LABEL_MAX else text[: LABEL_MAX - 1] + "…"
    return (
        f'<text x="{x}" y="{y}" font-family="Inter, sans-serif" font-size="9.5" fill="{muted}" '
        f'text-anchor="middle">{render.esc(text)}</text>'
    )


def _load(areas: list[str]) -> tuple[Registry, list[str]]:
    reg, skipped = Registry(), []
    for area in areas:
        try:
            mod = importlib.import_module(f"beonux_icons.catalog.{area}")
            _add_entries(reg, area, mod.ENTRIES)
        except Exception as exc:  # noqa: BLE001 - a half-written area must not stop the sheet
            skipped.append(f"{area} ({type(exc).__name__}: {str(exc)[:60]})")
    return reg, skipped


def sheet(reg: Registry, size: int, theme: str = "light") -> str:
    """Build the sheet SVG on the theme's card colour."""
    ink, muted, ground = INKS[theme]
    parts, y, n = [], PAD, 0
    for ctx in sorted(reg.entries):
        icons = sorted(reg.entries[ctx].items())
        parts.append(
            f'<text x="{PAD}" y="{y + 28}" font-family="Inter, sans-serif" font-size="18" font-weight="600" '
            f'fill="{ink}">{ctx} · {len(icons)}</text>'
        )
        y += HEAD_H
        for i, (name, icon) in enumerate(icons):
            col, row = i % COLS, i // COLS
            x0, y0 = PAD + col * CELL_W, y + row * (size + LABEL_H + 8)
            parts.append(_nest(_full(icon, size, theme), f"i{n}-", x0 + (CELL_W - size) / 2, y0))
            parts.append(_label(name, x0 + CELL_W / 2, y0 + size + 14, muted))
            n += 1
        y += -(-len(icons) // COLS) * (size + LABEL_H + 8) + PAD
    width = PAD * 2 + COLS * CELL_W
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" {render.XLINK_NS} viewBox="0 0 {width} {y}" '
        f'width="{width}" height="{y}">'
        f'<rect width="100%" height="100%" fill="{ground}"/>{"".join(parts)}</svg>\n'
    )


def main() -> None:
    """Write the sheet."""
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--size", type=int, default=48)
    ap.add_argument("--theme", choices=sorted(INKS), default="light")
    ap.add_argument("--areas", default=",".join(AREAS))
    args = ap.parse_args()
    reg, skipped = _load(args.areas.split(","))
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(sheet(reg, args.size, args.theme))
    total = sum(len(v) for v in reg.entries.values())
    print(f"{total} icons; skipped: {', '.join(skipped) or 'none'}")


if __name__ == "__main__":
    main()
