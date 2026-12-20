<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Architecture

beonux-icons is a generator. Python data describes every drawing and every
name; renderers turn a drawing into SVG text for a size and a theme; the
build writes freedesktop icon themes from them. Nothing is drawn by hand
in an editor, so a rule changed once changes every icon it covers.

## Data model

- **Glyph** (`beonux_icons/glyphs/base.py`): a drawing on the 24-unit grid,
  as three tuples of SVG path data: `fill` (closed shapes, glazed),
  `line` (open strokes) and `dot` (small solid marks), plus an optional
  `small` glyph hand-tuned for 16 and 24 px. Glyphs are immutable values.
- **Icon** (`beonux_icons/catalog/spec.py`): one drawn name: its kind
  (`ceramic`, `badge`, `device`, `emblem`, `folder`, `document`, `symbol`,
  `status`), its glyph, its hue or colour token, and flags (`symbolic`,
  `rtl`, `open_`).
- **Registry** (`beonux_icons/catalog/__init__.py`): every Icon by context
  (`apps`, `places`, ...) and name, plus alias tables that map further
  names to a drawn one, possibly in another context (`places/...` to
  `apps/...`). Loading checks the contract: known kinds and contexts, no
  name twice, every alias resolves, no alias loop.
- **Mark** (`beonux_icons/marks.py`): a static-site theme's logo: its
  keyword, a glyph (a catalogue glyph by reference, or a new drawing from
  `glyphs/marks_ssg.py`) and a hue family. Marks are not in the Registry:
  no icon theme ships them.
- **Meaning** (`beonux_icons/family/model.py`): one meaning of the web
  icon family: its web name, the catalogue icon whose Symbol is its line
  style, a flat hue, and its hand-drawn solid and flat (`Fill`: bodies,
  strokes and knock-outs) and duotone (`Duotone`: a tone) siblings
  ([STYLES.md](STYLES.md)). Not in the Registry: the family is web only.
- **Variant** (`beonux_icons/build.py`): one theme: its name, which kinds
  it draws, its colour theme (Porcelain or Dusk), accent preset and
  appearance (Mono, Tinted). A variant draws only what differs from the
  theme it inherits.

The registry, about 726 drawings and 1,377 aliases, lives in memory for one
build; nothing persists between builds except the files written.

## Pipeline

1. `catalog.load()` merges the area catalogues (actions, status, apps,
   files, then core, the Design System's own names) into the Registry.
2. For each Variant, `_full_renderer` picks the renderer for an Icon's kind
   (`beonux_icons/render.py`) with the colours from `beonux_icons/palette.py`
   (Design System tokens, and colours derived in OKLCH: deepened badge
   fills, preset accents and folders, Dusk overrides).
3. Each Icon is written at `scalable` (128), 32, 24 and 16; symbolic Icons
   also as `-symbolic`, fitted to the pixel grid at 16 and 24 px
   (`beonux_icons/fit.py`), stroked and then outlined by picosvg
   (`beonux_icons/outline.py`) with the GTK status class on status parts.
4. The base theme also gets the world flags (`beonux_icons/flags/`,
   docs/FLAGS.md): each drawn from its construction sheet on the round
   flag's square field and composed on the golden ladder
   (`beonux_icons/flags/golden.py`), written once to `scalable/intl/flag-<code>.svg`, with aliases
   as symlinks. `make web` (or `make flags` alone) writes
   the same drawings for the web to `build/web/flags/`.
5. Aliases become relative symlinks; `@2x` directories link to the next
   size up; `brand.install` adds the logo from `brand/logo/`.
6. `index.theme` lists every directory with its size and type.

Separately, `beonux_icons/web.py` (`make web`) renders every Mark into
`build/web/ssg-themes/`: the Symbol as a header logo (adaptive, light,
dark and `currentColor`), the plain glyph in its hue at 16 px as a
favicon and at 128 as an icon (no tile), and `index.json`. That folder is the web subset published
to cloudcdn.pro ([THEME-MARKS.md](THEME-MARKS.md)), with
`build/web/glyphs/`, which `beonux_icons/web_glyphs.py` fills with the
`-symbolic` drawing of each catalogue icon a website uses, in
`currentColor` ([WEB-GLYPHS.md](WEB-GLYPHS.md)), and `build/web/icons/`,
which `beonux_icons/family/web.py` fills with every family meaning in
line, solid, duotone and flat at 24 and 16 px, a sprite per style and
`index.json` ([STYLES.md](STYLES.md)). The filled styles are united and
knocked out with picosvg's path booleans.

The tools (`tools/`) read the built themes: `coverage.py` writes
`docs/COVERAGE.md`, `svgsheet.py` and `context.py` write review sheets,
`gtk_check.py` loads the theme through real GTK 3. `review.py` and
`review_art.py` (`make review`) turn the web subset and `brand/logo/` into
the generated pages and drawings of the review document, which
`docs/review/beonux-icons-review.tex` and its class `beonux-review.cls`
set with LuaLaTeX ([docs/review/](review/README.md)).

## Trust boundaries

The generator reads only this repository: its Python sources, `data/`
and `brand/logo/`. `tools/context.py` also embeds two wallpaper files
named on its command line, as base64, without parsing them. No other code path
reads input from the network or from another user, except one in
`make review`: `tools/review_art.py` downloads the Fold wallpaper for the
review's cover from cloudcdn.pro and uses it only if its SHA-256 matches
the pinned value; magick decodes it, and no Python code parses it. Its output is checked
instead: every built SVG is parsed by `scripts/check_svgs.py` and rejected
if it holds script, an event handler, an embedded document, a bitmap, a
style sheet, an animation, a processing instruction, a document type
declaration, a foreign element or an external reference. That checker is
the one parser of files this code did not write, so it is the fuzz target
(`fuzz/fuzz_check_svgs.py`, run by ClusterFuzzLite).

## Decisions

The decisions behind this shape are recorded in [docs/adr/](adr/index.md).
