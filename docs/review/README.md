<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# The beonux Icons Review

The review sets every beonux mark the web uses on Porcelain and Dusk, at
the sizes it ships: the logo from the brand kit, the theme marks and their
inks, the web glyphs, the web icon family in line, solid, duotone and
flat, and the round flags with their golden-ratio rules.
Its layout is the Build Workbook 0.0.2's: A4 landscape, Inter, an eyebrow
with a teal pill, a bold title and a lede, Porcelain and Dusk panels side
by side, a running footer, a contents page with dotted leaders, and a
cover on the Fold wallpaper.

| File | What it is |
| :--- | :--- |
| `beonux-review.cls` | The LuaLaTeX class: page geometry, colour tokens, fonts, eyebrow and pill, `\reviewpage`, `\panelpair`, the specimen cells and ladder, spec tables, KEEP and REPLACE tags, the cover, the contents and the footer |
| `beonux-icons-review.tex` | The document: the cover, the prose, the logo page and its KEEP and REPLACE table, the flag rules; it inputs the generated pages |
| `beonux-icons-review-<version>.pdf` | The built review, committed; the README links its cloudcdn.pro copy |

## Rebuild it

```sh
make review
```

`make review` runs `make web`, then `tools/review.py`, which reads the web
subset in `build/web/` (`ssg-themes/`, `glyphs/`, `icons/` and `flags/`
with their `index.json`) and the brand kit's files in `brand/logo/`, and writes into
`build/review/`:

- `review-data.tex` (version, month, flag counts and the golden ladder
  from `beonux_icons/flags/golden.py`), `review-marks.tex`,
  `review-glyphs.tex`, `review-family.tex` and `review-flags.tex`;
- every drawing as a one-page PDF (rsvg-convert), inked for its surface:
  a theme mark in its own Porcelain or Dusk ink from `index.json`, its
  16 px rung the hand-tuned favicon drawing; a web glyph, and the icon
  family's line, solid and duotone styles, in the surface's text-primary
  (`#2A2320`, `#F1F0F8`), each 16 px rung its own 16 px file; a flat icon
  and a flag as drawn, on both.

LuaLaTeX then runs three times (contents and the cover overlay need the
earlier passes) and the PDF is copied to
`docs/review/beonux-icons-review-<version>.pdf`, with the cover at 192 dpi
in `build/review/review-cover-<version>.png` for cloudcdn.pro. The build
fails on a missing glyph, an overfull box, or a page count other than the
generator's: a panel too tall for its page would otherwise move to the
next page and leave its head alone.

It needs LuaLaTeX from TeX Live with `fontspec`, `tcolorbox`, `tikz` and
the `inter` and `jetbrainsmono-otf` fonts (used by file name, so system
fonts never change the output), plus rsvg-convert, magick and pdftoppm
([DEVELOPMENT.md](../../DEVELOPMENT.md)).

## The cover wallpaper

The Fold wallpaper is the Design System's and is not kept here (AGENTS.md
rule 4). `tools/review_art.py` downloads
`https://cloudcdn.pro/stocks/images/beonux-fold-dark-1920.webp`, checks it
against a pinned SHA-256 and converts it to PNG with magick, with no
timestamps. Offline, pass a local copy with
`make review FOLD=/path/to/beonux-fold-dark-1920.webp` (checked against
the same hash). If neither is available, or the file has changed, the
class draws a Dusk gradient and the build says so; do not commit a PDF
built that way.

## Reproducible

Two builds of the same commit give a byte-identical PDF, from any
directory: `SOURCE_DATE_EPOCH` is the time of the commit that last
changed `pyproject.toml` (the version), with `FORCE_SOURCE_DATE=1`, so
committing the PDF does not change what the next build writes. The
PDF's ID comes from the version, the build path and TeX banner are
suppressed, and the fonts are TeX Live's own. A different TeX Live or
librsvg release can change the bytes, not the drawings.

## The logo table

The logo page's table records which served logo files are current. The
outdated `cloudcdn.pro/beonux/v1/logos/beonux.svg` (a mountain in a disc,
April 2026) is described there and never bundled: the review shows only
brand kit masters.
