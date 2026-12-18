"""The beonux logo in the icon theme: start-here and distributor-logo.

The logo is never redrawn here. `brand/logo/` holds unchanged copies of the
brand kit's files (beonux-brand-kit 0.0.1); this module only frames them in a
square icon canvas and picks the kit's drawing for the size:

- the master for 32 px and up, the heavier 24 drawing at 24 px, the heaviest
  16 drawing at 16 px (the kit's own size rules);
- beonux Black in `Beonux`, beonux White in `Beonux-Dark`: the symbol never
  sits on a tile (only the kit's avatars put it on a background);
- `-symbolic` is the kit's `start-here-symbolic.svg`, byte for byte.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from pathlib import Path

LOGO = Path(__file__).resolve().parent.parent / "brand" / "logo"
VIEWBOX = re.compile(r'viewBox="([^"]+)"')
PATH = re.compile(r'<path fill="(#[0-9A-F]{6})" d="([^"]+)"')
NAMES = {"places": ("start-here",), "apps": ("distributor-logo",)}
COLOUR = {"Beonux": "black", "Beonux-Dark": "white"}
# Symbol height as a share of the canvas: the kit's 16 px icon fills 94%;
# from 32 px the symbol matches the app tiles' 108/128.
HEIGHT = {16: 0.94, 24: 0.94, 32: 0.84, 128: 0.84}
DRAWING = {16: "-16", 24: "-24", 32: "", 128: ""}


def names() -> set[str]:
    """Every name the logo answers, symbolic included."""
    return {f"{n}{s}" for group in NAMES.values() for n in group for s in ("", "-symbolic")}


def framed(colour: str, px: int) -> str:
    """The kit's symbol for `px`, centred in a px x px icon canvas."""
    src = (LOGO / f"beonux-symbol{DRAWING[px]}-{colour}.svg").read_text(encoding="utf-8")
    x, y, w, h = (float(v) for v in VIEWBOX.search(src).group(1).split())
    k = HEIGHT[px] * px / h
    tx, ty = (px - w * k) / 2 - x * k, (px - h * k) / 2 - y * k
    paths = "".join(f'<path fill="{fill}" d="{d}"/>' for fill, d in PATH.findall(src))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {px} {px}" width="{px}" height="{px}">'
        f'<title>beonux</title><g transform="translate({tx:.3f} {ty:.3f}) scale({k:.4f})">{paths}</g></svg>\n'
    )


def install(root: Path, theme: str, sizes: tuple[tuple[str, int], ...], symbolic: tuple[str, ...]) -> Iterator[Path]:
    """Write the logo into one theme; yield each file and link written."""
    colour = COLOUR.get(theme)
    if colour is None:
        return
    first, *others = [(ctx, n) for ctx, group in NAMES.items() for n in group]
    jobs = [(folder, px, "") for folder, px in sizes]
    if theme == "Beonux":
        jobs += [(folder, 0, "-symbolic") for folder in symbolic]
    for folder, px, tail in jobs:
        home = root / folder / first[0] / f"{first[1]}{tail}.svg"
        home.parent.mkdir(parents=True, exist_ok=True)
        body = (LOGO / "start-here-symbolic.svg").read_text(encoding="utf-8") if tail else framed(colour, px)
        home.write_text(body, encoding="utf-8")
        yield home
        for ctx, name in others:
            link = root / folder / ctx / f"{name}{tail}.svg"
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(Path("..") / first[0] / home.name)
            yield link
