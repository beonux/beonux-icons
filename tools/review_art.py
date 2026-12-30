"""The drawings of the beonux Icons Review, as PDF pages LuaLaTeX can place.

Every drawing comes from this repository: the web subset `make web` writes
(theme marks, web glyphs, flags) and the brand kit's files in
`brand/logo/`. A drawing that draws in ``currentColor`` is inked for the
surface it sits on first (the mark's own ink from ``index.json``, or the
surface's text-primary for a glyph), then rsvg-convert turns each SVG
into a one-page PDF. Nothing here edits a drawing's geometry.

The cover's Fold wallpaper is not kept in this repository (AGENTS.md
rule 4): `fold` fetches the Design System's published copy, checks it
against a pinned SHA-256 and converts it to PNG with magick. When it
cannot (offline, or the file changed), the class draws a Dusk gradient
instead and the build says so.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RSVG = shutil.which("rsvg-convert") or "/usr/bin/rsvg-convert"
MAGICK = shutil.which("magick") or "/usr/bin/magick"
FOLD_URL = "https://cloudcdn.pro/stocks/images/beonux-fold-dark-1920.webp"
FOLD_SHA256 = "71401235f2d63028ca5c65b484207d6cea26888f0f59b8ff44a40f1d69d24639"
FOLD_PNG = "review-fold.png"
STYLE = re.compile(r"<style>.*?</style>", re.S)
TITLE = re.compile(r"<title>.*?</title>", re.S)
SVG_OPEN = "<svg "
BLACK = "#14131A"


def inked(svg: str, ink: str) -> str:
    """`svg` with every ``currentColor`` set to `ink` and its style sheet and title dropped."""
    return TITLE.sub("", STYLE.sub("", svg)).replace("currentColor", ink)


def solid(svg: str, fill: str = BLACK) -> str:
    """A brand file whose colour lives in a style sheet (the favicon), filled with `fill` instead."""
    if "<style>" not in svg:
        return svg
    return STYLE.sub("", svg).replace(SVG_OPEN, f'{SVG_OPEN}fill="{fill}" ', 1)


class Art:
    """The SVGs to render, by the name the LaTeX source asks for (``marks/academic-light``)."""

    def __init__(self, out: Path) -> None:
        """Collect drawings under `out`; nothing is written until `render`."""
        self.out = out
        self.jobs: dict[str, str] = {}

    def add(self, name: str, svg: str) -> str:
        """Queue `svg` as `name`; return the name to pass to ``\\img``."""
        self.jobs[name] = svg
        return name

    def render(self) -> int:
        """Write every queued SVG and convert it to `<name>.pdf`; return how many."""
        for name, svg in self.jobs.items():
            path = self.out / "svg" / f"{name}.svg"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(svg, encoding="utf-8")
            (self.out / name).parent.mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as pool:
            list(pool.map(self._convert, self.jobs))
        return len(self.jobs)

    def _convert(self, name: str) -> None:
        src, dst = self.out / "svg" / f"{name}.svg", self.out / f"{name}.pdf"
        subprocess.run([RSVG, "-f", "pdf", "-o", str(dst), str(src)], check=True)  # noqa: S603 - fixed local tool, our own files


def brand(art: Art, logo: Path) -> int:
    """Queue every brand kit file in `logo` as ``brand/<stem>``; return how many."""
    files = sorted(logo.glob("*.svg"))
    for path in files:
        art.add(f"brand/{path.stem}", solid(path.read_text(encoding="utf-8")))
    return len(files)


def _verified(data: bytes) -> bool:
    return hashlib.sha256(data).hexdigest() == FOLD_SHA256


def _download() -> bytes:
    # cloudcdn.pro answers 403 to urllib's default User-Agent, so the build names itself.
    request = urllib.request.Request(FOLD_URL, headers={"User-Agent": "beonux-icons make review"})
    with urllib.request.urlopen(request, timeout=30) as reply:  # noqa: S310 - fixed https URL, checked by SHA-256
        return reply.read()


def fold(out: Path, local: Path | None = None) -> str:
    """Write the cover wallpaper as `out/review-fold.png`; return how it was found."""
    target = out / FOLD_PNG
    target.unlink(missing_ok=True)
    try:
        data = local.read_bytes() if local else _download()
    except OSError as error:
        return f"Fold wallpaper unavailable ({error}): Dusk gradient cover"
    if not _verified(data):
        return "Fold wallpaper does not match its pinned SHA-256: Dusk gradient cover"
    webp = out / "review-fold.webp"
    webp.write_bytes(data)
    try:
        subprocess.run(  # noqa: S603 - fixed local tool, a file checked by SHA-256
            [MAGICK, str(webp), "-strip", "-define", "png:exclude-chunks=date,time", str(target)],
            check=True,
        )
    except (OSError, subprocess.CalledProcessError) as error:
        target.unlink(missing_ok=True)
        return f"Fold wallpaper not converted ({error}): Dusk gradient cover"
    return f"Fold wallpaper verified ({FOLD_SHA256[:12]}): {target.name}"
