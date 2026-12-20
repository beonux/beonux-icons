<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0005. Theme marks and the web subset

- Status: Accepted
- Date: 2026-12-20

## Context

Every theme of the static-site themes gallery needs a logo for its
header and a favicon, and the owner wants them drawn as original beonux
glyphs, served from cloudcdn.pro like every other image on the sites.
AGENTS.md rule 6 sent only the README logo there.

## Decision

- Each theme gets a mark in `beonux_icons/marks.py`: a glyph and a hue
  family, named `ssg-<keyword>`. A meaning beonux already draws reuses
  the catalogue's glyph object; the rest are drawn in
  `glyphs/marks_ssg.py`, held to the same tests.
- Marks stay out of the freedesktop themes: a website is not an app on
  the computer, and the Design System keeps the tile for things you open.
- `make web` renders the web subset into `build/web/ssg-themes/`: the
  Symbol in the text colour as the header logo, and the plain glyph in the
  mark's hue as the favicon and icon. No web file carries the squircle
  tile: it means "this opens an app", and a website is not one (owner's
  decision, 2026-12-20). It is generated and not committed; the owner
  publishes it to cloudcdn.pro. Rule 6 now names it.
- The web subset also carries `build/web/glyphs/`: the catalogue Symbols a
  website uses (menu, search, close, arrows, a cart, a chart), each the
  icon's own `-symbolic` drawing in `currentColor`, never a web-only
  drawing and never a tile (docs/WEB-GLYPHS.md, 2026-12-20).

## Consequences

- One glyph source still feeds every use: a change to a reused glyph
  changes the OS icon and the theme mark together.
- `make check` exports the subset and scans it for inert SVG.
- The web recipe is not yet in the Design System (docs/DESIGN-DELTA.md).
