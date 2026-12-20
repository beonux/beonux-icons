"""Write a live-SVG review page of the web icon family (docs/STYLES.md).

Usage: python3 -m tools.family_sheet <out.html> [--batch N [N ...]]

The Build Workbook's specimen style (Build the icon themes, p. 21): every
drawing on Porcelain and Dusk side by side, inked per surface, sentence-
case captions, one row per style with a hero and a contact-sheet ladder
at 16, 24 and 32 px, then each meaning at 48 and 160 px in all four
styles, and the 16 px file magnified 4x, pixel for pixel (a canvas
drawn at 16 px and scaled without smoothing). Everything else is live:
the page inlines the exported SVG.
"""

from __future__ import annotations

import argparse
import html
import re
import urllib.parse
from pathlib import Path

from beonux_icons import catalog
from beonux_icons.family import BATCHES, render, web
from beonux_icons.family.model import Meaning

SURFACES = (("Porcelain", "#FBF8F3", "#2A2320", "#6B605A"), ("Dusk", "#16172A", "#F1F0F8", "#A9A8BC"))
LADDER = (16, 24, 32)
DETAIL = (48, 64, 160)
MAGNIFY = 4  # the 16 px file, pixel for pixel, at this scale
CAPTION = {
    "line": "Line: the Symbol, stroke 1.5, round caps and joins",
    "solid": "Solid: one filled outline, 2-unit knock-outs",
    "duotone": "Duotone: the line over its tone, one colour at 30%",
    "flat": "Flat: the hue's two stops, no outline, plate or gradient",
}
CSS = """
*{box-sizing:border-box}
body{margin:0;background:#F3EEE6;color:#2A2320;font:15px/1.55 Inter,system-ui,sans-serif}
main{max-width:1320px;margin:0 auto;padding:48px 40px 96px}
h1{font-size:34px;letter-spacing:-.02em;margin:0 0 8px}
h2{font-size:24px;letter-spacing:-.015em;margin:0 0 6px}
.eyebrow{font-size:11px;letter-spacing:.08em;font-weight:600;color:#6B605A;margin:0 0 6px}
.lede{color:#6B605A;max-width:72ch;margin:0 0 20px}
.sec{margin-top:56px;padding-top:24px;border-top:1px solid #2A23201f}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.panel{border-radius:18px;padding:20px}
.ptitle{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;opacity:.7;margin:0 0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:20px 12px}
.spec{margin:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px}
.hero{height:56px;display:flex;align-items:center;justify-content:center}
.ladder{display:flex;gap:10px;align-items:flex-end;justify-content:center}
.ladder span{display:flex;flex-direction:column;align-items:center;gap:2px}
.ladder i{font-style:normal;font-size:10px;opacity:.7}
figcaption{font-size:13px;font-weight:600;line-height:1.3}
figcaption small{display:block;font-weight:400;font-size:11.5px;opacity:.7}
.detail{display:flex;gap:18px;align-items:flex-end;margin-bottom:16px}
.detail figure{margin:0;text-align:center;font-size:11px}
canvas.px{image-rendering:pixelated;width:64px;height:64px}
@media (max-width:900px){.pair{grid-template-columns:1fr}
}
"""
_SIZE = re.compile(r'\s(width|height)="\d+"')


def inked(text: str, ink: str, px: int) -> str:
    """An exported SVG inlined at `px`, currentColor resolved to `ink`."""
    text = re.sub(r"<title>.*?</title>", "", _SIZE.sub("", text, count=2))
    return text.replace("<svg ", f'<svg width="{px}" height="{px}" style="color:{ink}" aria-hidden="true" ', 1)


PIXELS = """<script>
for (const c of document.querySelectorAll("canvas.px")) {
  const img = new Image();
  img.onload = () => c.getContext("2d").drawImage(img, 0, 0, 16, 16);
  img.src = c.dataset.src;
}
</script>"""


def pixels(text: str, ink: str) -> str:
    """The 16 px file rasterised at 16 px in the browser and shown magnified, smoothing off."""
    src = "data:image/svg+xml," + urllib.parse.quote(text.replace("currentColor", ink))
    return f'<canvas class="px" width="16" height="16" data-src="{html.escape(src)}"></canvas>'


def _file(m: Meaning, style: str, px: int, reg: catalog.Registry) -> str:
    return web.svg(m, style, 16 if px <= 20 else 24, reg)  # noqa: PLR2004 - the 16 px file serves 20 px and below


def _cell(m: Meaning, style: str, ink: str, reg: catalog.Registry) -> str:
    rungs = "".join(f"<span>{inked(_file(m, style, z, reg), ink, z)}<i>{z}</i></span>" for z in LADDER)
    return (
        f'<figure class="spec"><div class="hero">{inked(_file(m, style, 48, reg), ink, 48)}</div>'
        f'<div class="ladder">{rungs}</div>'
        f"<figcaption>{html.escape(m.title)}<small>{m.name}</small></figcaption></figure>"
    )


def _panels(fill) -> str:
    out = []
    for name, bg, ink, muted in SURFACES:
        out.append(
            f'<section class="panel" style="background:{bg};color:{ink}"><p class="ptitle" style="color:{muted}">'
            f"{name}</p>{fill(ink)}</section>"
        )
    return '<div class="pair">' + "".join(out) + "</div>"


def style_row(style: str, batch: tuple[Meaning, ...], reg: catalog.Registry) -> str:
    """One style: every meaning with its hero and ladder, on both surfaces."""

    def grid(ink: str) -> str:
        return '<div class="grid">' + "".join(_cell(m, style, ink, reg) for m in batch) + "</div>"

    head = f'<header class="sec" id="{style}"><p class="eyebrow">STYLE</p><h2>{CAPTION[style]}</h2></header>'
    return head + _panels(grid)


def meaning_row(m: Meaning, reg: catalog.Registry) -> str:
    """One meaning in the four styles, 16 px magnified, then 48, 64 and 160 px, on both surfaces."""

    def detail(ink: str) -> str:
        magnified = "".join(
            f"<figure>{pixels(_file(m, s, 16, reg), ink)}<br>{s.capitalize()}, 16 x{MAGNIFY}</figure>"
            for s in render.STYLES
        )
        rows = (
            "".join(
                f"<figure>{inked(_file(m, s, z, reg), ink, z)}<br>{s.capitalize()}, {z}</figure>" for s in render.STYLES
            )
            for z in DETAIL
        )
        return "".join(f'<div class="detail">{r}</div>' for r in (magnified, *rows))

    head = f'<header class="sec"><p class="eyebrow">{m.category.upper()} | {m.hue}</p><h2>{html.escape(m.title)}</h2>'
    aliases = ", ".join(m.aliases)
    return (
        head
        + f'<p class="lede"><code>{m.name}</code> from <code>{m.source}</code>; also {aliases}.</p></header>'
        + _panels(detail)
    )


def _label(numbers: list[int]) -> str:
    if len(numbers) == 1:
        return f"Batch {numbers[0]}"
    return "Batches " + ", ".join(map(str, numbers[:-1])) + f" and {numbers[-1]}"


def page(batches: dict[int, tuple[Meaning, ...]]) -> str:
    """The whole review page for one or more batches, every style first, then each meaning."""
    reg = catalog.load()
    meanings = tuple(m for batch in batches.values() for m in batch)
    label = _label(list(batches))
    body = "".join(style_row(s, meanings, reg) for s in render.STYLES) + "".join(meaning_row(m, reg) for m in meanings)
    return (
        "<!doctype html><html lang=en><meta charset=utf-8>"
        "<meta name=viewport content='width=device-width,initial-scale=1'>"
        f"<title>beonux icons, family {label.lower()}</title><style>{CSS}</style><main>"
        f'<p class="eyebrow">BEONUX ICONS | WEB FAMILY</p><h1>{label}: {len(meanings)} meanings in four styles</h1>'
        '<p class="lede">Live SVG from <code>make web</code>, inked per surface. Ladders at 16 (the hand-tuned 16 px '
        "file), 24 and 32 px; heroes at 48; each meaning below at 16 px magnified 4x (pixel for pixel), then 48, "
        "64 and 160 px. Zoom in: only the magnified 16 px row is rasterised.</p>"
        f"{body}</main>{PIXELS}</html>\n"
    )


def main() -> None:
    """Write the review page for one or more batches (the last batch by default)."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--batch", type=int, nargs="+", default=[len(BATCHES)])
    args = ap.parse_args()
    Path(args.out).write_text(page({n: BATCHES[n - 1] for n in args.batch}), encoding="utf-8")


if __name__ == "__main__":
    main()
