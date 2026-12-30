"""Write the beonux Icons Review's generated LaTeX and drawings (docs/review/).

Usage: python3 -m tools.review <web-dir> <out-dir> --version 0.0.2 [--epoch N] [--fold FILE]

`<web-dir>` is what `make web` writes (``ssg-themes/``, ``glyphs/``,
``icons/`` and ``flags/``, each with ``index.json``). This writes into `<out-dir>`:

- ``review-data.tex``: the version, the date and the flag numbers;
- ``review-marks.tex``, ``review-glyphs.tex``, ``review-family.tex`` and
  ``review-flags.tex``:
  the specimen pages, one ``\\reviewpage`` and ``\\panelpair`` each;
- ``brand/``, ``marks/``, ``glyphs/``, ``family/`` and ``flags/``: every drawing as a
  PDF page, inked per surface (`tools.review_art`);
- ``review-fold.png``: the cover wallpaper, when it can be verified.

`docs/review/beonux-icons-review.tex` holds the prose and inputs these;
`make review` runs both and LuaLaTeX. A mark is inked as the web subset
inks it: its Porcelain ink on Porcelain and its Dusk ink on Dusk, its
16 px rung the hand-tuned favicon drawing. A web glyph, and the icon
family's line, solid and duotone styles, take the surface's text-primary;
flat keeps its hue's two inks. A flag is the same drawing on both surfaces.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path

from beonux_icons import palette
from beonux_icons.flags import golden

from .review_art import Art, brand, fold, inked

# The pages beonux-icons-review.tex writes itself: cover, contents, logo and the flag rules.
STATIC_PAGES = 4
LOGO = Path(__file__).resolve().parent.parent / "brand" / "logo"
SURFACES = ("light", "dark")  # Porcelain, Dusk
GLYPH_INK = {s: palette.THEMES[s]["text-primary"] for s in SURFACES}
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")  # fmt: skip
SPECIAL = {c: f"\\{c}" for c in "&%$#_{}"} | {
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "\\": r"\textbackslash{}",
}


def tex(text: str) -> str:
    """`text` with LaTeX's special characters escaped."""
    return "".join(SPECIAL.get(c, c) for c in text)


def sentence(text: str) -> str:
    """`text` with a capital first letter."""
    return text[:1].upper() + text[1:]


def chunks(seq: list, size: int) -> list[list]:
    """`seq` in pages of `size`."""
    return [seq[i : i + size] for i in range(0, len(seq), size)]


def picture(name: str, px: int) -> str:
    """A drawing at `px` CSS pixels high."""
    return f"\\img{{{name}}}{{{px}}}"


def ladder(*rungs: tuple[str, int]) -> str:
    """The ladder of one specimen: each drawing at its size, its size underneath."""
    return "\\rungsep".join(f"\\rung{{{picture(name, px)}}}{{{px}}}" for name, px in rungs)


def spec(macro: str, box: str, hero: str, rungs: str, caption: tuple[str, str]) -> str:
    """One specimen cell."""
    name, note = caption
    return f"\\{macro}{{{box}}}{{{hero}}}{{{rungs}}}{{{tex(name)}}}{{{tex(note)}}}%\n"


def page(title: str, lede: str, head: tuple[str, str, str]) -> str:
    """The head of one page: eyebrow (section, sub, pill), title and lede."""
    section, sub, pill = head
    return f"\\reviewpage{{{section}}}{{{sub}}}{{{pill}}}{{{tex(title)}}}{{{lede}}}\n"


def pair(cols: int, cells: dict[str, list[str]], gap: str = "3mm") -> str:
    """A Porcelain and a Dusk panel of `cols` columns, `gap` between rows."""
    sides = ["\\specbreak\n".join("".join(row) for row in chunks(cells[s], cols)) for s in SURFACES]
    return f"\\panelpair[{gap}]{{{cols}}}%\n{{{sides[0]}}}%\n{{{sides[1]}}}\n"


def read(path: Path) -> str:
    """A UTF-8 file's text."""
    return path.read_text(encoding="utf-8")


def mark_cell(art: Art, folder: Path, mark: dict, surface: str) -> str:
    """One theme mark on one surface: 48 px, then 16 (favicon), 24 and 32."""
    key, ink = mark["keyword"], mark["inks"][surface]
    sym = art.add(f"marks/{key}-{surface}", inked(read(folder / f"{key}-symbolic.svg"), ink))
    fav = art.add(f"marks/{key}-{surface}-16", inked(read(folder / f"{key}-favicon.svg"), ink))
    rungs = ladder((fav, 16), (sym, 24), (sym, 32))
    return spec("spec", "13.5mm", picture(sym, 48), rungs, (mark["title"], sentence(mark["meaning"])))


def mark_pages(art: Art, web: Path) -> str:
    """The theme mark pages, twelve marks each, then the inks table."""
    folder = web / "ssg-themes"
    marks = json.loads(read(folder / "index.json"))
    parts = chunks(marks, 12)
    out = []
    for i, part in enumerate(parts, 1):
        cells = {s: [mark_cell(art, folder, m, s) for m in part] for s in SURFACES}
        out += [page(f"Theme marks {i} of {len(parts)}", "\\markslede", ("Web", "Theme marks", "SSG")), pair(4, cells)]
    return "".join(out) + inks_page(marks)


def ink_rows(marks: list[dict]) -> str:
    """The rows of one inks table."""
    rows = []
    for m in marks:
        light, dark = (m["inks"][s] for s in SURFACES)
        rows.append(
            f"{tex(m['title'])} & {m['hue']} & \\swatch{{{light[1:]}}}\\code{{\\{light}}} & "
            f"\\swatch{{{dark[1:]}}}\\code{{\\{dark}}}"
        )
    return "\\specrow\n".join(rows) + "\\specend\n"


def inks_page(marks: list[dict]) -> str:
    """Every mark's hue and its ink on each surface, in two tables side by side."""
    head = "\\spechead{Theme} & \\spechead{Hue} & \\spechead{Porcelain ink} & \\spechead{Dusk ink}\\specheadrule\n"
    half = (len(marks) + 1) // 2
    tables = [
        f"\\begin{{minipage}}[t]{{\\dimexpr(\\linewidth-8mm)/2\\relax}}\\begin{{spectable}}{{LLLL}}\n{head}"
        f"{ink_rows(part)}\\end{{spectable}}\\end{{minipage}}"
        for part in (marks[:half], marks[half:])
    ]
    return page("Theme mark inks", "\\inkslede", ("Web", "Theme marks", "SSG")) + "\\hfill".join(tables) + "\n"


def glyph_cell(art: Art, folder: Path, glyph: dict, surface: str) -> str:
    """One web glyph on one surface: 32 px, then 16 (its 16 px file, where it has one) and 24."""
    ink = GLYPH_INK[surface]
    name = art.add(f"glyphs/{glyph['name']}-{surface}", inked(read(folder / glyph["file"]), ink))
    small = art.add(
        f"glyphs/{glyph['name']}-{surface}-16", inked(read(folder / glyph.get("file_16", glyph["file"])), ink)
    )
    return spec("spec", "8.6mm", picture(name, 32), ladder((small, 16), (name, 24)), (glyph["title"], glyph["name"]))


def glyph_pages(art: Art, web: Path) -> str:
    """The web glyph pages, twenty glyphs each."""
    folder = web / "glyphs"
    glyphs = json.loads(read(folder / "index.json"))
    parts = chunks(glyphs, 20)
    out = []
    for i, part in enumerate(parts, 1):
        cells = {s: [glyph_cell(art, folder, g, s) for g in part] for s in SURFACES}
        out += [
            page(f"Web glyphs {i} of {len(parts)}", "\\glyphslede", ("Web", "Glyphs", "UI")),
            pair(5, cells, "2.4mm"),
        ]
    return "".join(out)


def family_cell(art: Art, folder: Path, icon: dict, place: tuple[str, str]) -> str:
    """One meaning of the icon family in one style on one surface: 32 px, then 16 and 24.

    Line, solid and duotone draw in ``currentColor`` and take the surface's
    text-primary; flat carries its hue's two inks and is the same file on both.
    """
    style, surface = place
    files = icon["files"][style]
    key = f"family/{style}/{icon['name']}-{surface}"
    big = art.add(key, inked(read(folder / files["24"]), GLYPH_INK[surface]))
    small = art.add(f"{key}-16", inked(read(folder / files["16"]), GLYPH_INK[surface]))
    return spec("specxs", "8.6mm", picture(big, 32), ladder((small, 16), (big, 24)), (icon["title"], icon["name"]))


def family_pages(art: Art, web: Path) -> str:
    """The web icon family: one page per style, twenty-four meanings each."""
    folder = web / "icons"
    index = json.loads(read(folder / "index.json"))
    out = []
    for style in index["styles"]:
        parts = chunks(index["icons"], 24)
        for i, part in enumerate(parts, 1):
            cells = {s: [family_cell(art, folder, icon, (style, s)) for icon in part] for s in SURFACES}
            more = f" {i} of {len(parts)}" if len(parts) > 1 else ""
            head = page(
                f"Icon family: {style.capitalize()}{more}", f"\\familylede{style}", ("Web", "Icon family", style)
            )
            out += [head, pair(6, cells, "2mm")]
    return "".join(out)


def flag_pages(art: Art, web: Path) -> str:
    """The flag pages, twenty-four flags each; one drawing serves both surfaces."""
    folder = web / "flags"
    flags = json.loads(read(folder / "index.json"))
    parts = chunks(flags, 24)
    out = []
    for i, part in enumerate(parts, 1):
        cells = []
        for f in part:
            name = art.add(f"flags/{f['code']}", read(folder / f["file"]))
            steps = ladder((name, 16), (name, 24))
            cells.append(spec("specxs", "8.6mm", picture(name, 32), steps, (f["name"], f["code"])))
        head = page(f"Flags {i} of {len(parts)}", "\\flagslede", ("International", "Flags", "Round"))
        out += [head, pair(6, dict.fromkeys(SURFACES, cells), "2mm")]
    return "".join(out)


def length(value: float) -> str:
    """A golden-ratio length as the docs write it: two decimals."""
    return f"{value:.2f}"


def facts(version: str, epoch: int, web: Path) -> str:
    """The version, the date and the flag numbers the prose quotes."""
    flags = json.loads(read(web / "flags" / "index.json"))
    aliases = sum(1 for f in flags if "same_as" in f)
    stamp = time.gmtime(epoch)
    ladder_ = ", ".join(length(golden.size(k)) for k in range(1, 5))
    positions = ", ".join(length(golden.position(i)) for i in range(-3, 4))
    ident = hashlib.sha256(f"beonux Icons Review {version}".encode()).hexdigest()[:32].upper()
    return (
        f"\\pdfvariable trailerid {{[<{ident}><{ident}>]}}\n"
        f"\\reviewversion{{{version}}}\n\\reviewdate{{{MONTHS[stamp.tm_mon - 1]} {stamp.tm_year}}}\n"
        f"\\newcommand\\flagcodes{{{len(flags)}}}\n\\newcommand\\flagdrawings{{{len(flags) - aliases}}}\n"
        f"\\newcommand\\flagaliases{{{aliases}}}\n\\newcommand\\flagladder{{{ladder_}}}\n"
        f"\\newcommand\\flagpositions{{{positions}}}\n\\newcommand\\flagradius{{{length(golden.R)}}}\n"
        f"\\newcommand\\flagsliver{{{length(golden.MIN_BAND)}}}\n"
    )


def main() -> None:
    """Write the generated LaTeX and every drawing; report what was written."""
    ap = argparse.ArgumentParser()
    ap.add_argument("web", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--version", required=True)
    ap.add_argument("--epoch", type=int, default=0)
    ap.add_argument("--fold", type=Path, default=None, help="a local copy of the Fold wallpaper (checked by SHA-256)")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    art = Art(args.out)
    files = {
        "review-marks.tex": mark_pages(art, args.web),
        "review-glyphs.tex": glyph_pages(art, args.web),
        "review-family.tex": family_pages(art, args.web),
        "review-flags.tex": flag_pages(art, args.web),
    }
    pages = STATIC_PAGES + sum(text.count("\\reviewpage{") for text in files.values())
    files["review-data.tex"] = facts(args.version, args.epoch, args.web) + f"\\reviewpages{{{pages}}}\n"
    for name, text in files.items():
        (args.out / name).write_text(text, encoding="utf-8")
    brand(art, LOGO)
    print(f"review: {len(files)} LaTeX files, {pages} pages, {art.render()} drawings")
    print(f"review: {fold(args.out, args.fold)}")


if __name__ == "__main__":
    main()
