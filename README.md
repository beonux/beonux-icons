# beonux-icons

The beonux icon themes. Every icon is an SVG, generated from one glyph source and held to
the beonux Design System (Iconography). The rule that shapes the set: **the squircle means
"this opens an app"**.

| Tier | Drawn as | Where |
| --- | --- | --- |
| App icons | Ceramic tile, n = 5 superellipse | `apps`, `categories` |
| Settings badges | flat hue squircle, white Symbol | Settings panes in `apps` |
| Objects | Ceramic folders, plate-less glazed devices, porcelain file sheets with a hue fold and foot band | `places`, `devices`, `mimetypes` |
| Emblems | filled disc, white rim, white glyph | `emblems` |
| Symbols | `currentColor`, shipped as outlines with GTK `success` / `warning` / `error` classes | `-symbolic` everywhere, `actions` |

The tile renderer matches the Design System's masters pixel for pixel (the tests pin the
tile geometry and the glyph transform).

## What is in a build

| | |
| --- | --- |
| Original drawings | 723: symbols 291, status art 112, app tiles 106, file types 83, devices 47, Settings badges 36, folders 27, emblems 21 |
| Aliases | 1368 symlinks (freedesktop, GNOME, KDE, Xfce and stock names); one drawing per meaning, never two copies |
| Names answered | 4358 in `Beonux`, including the beonux logo (`start-here`, `distributor-logo`) |
| Sizes | `scalable` masters, hand-tuned `32`, `24` and `16`, `16@2x` / `24@2x` / `32@2x`, `symbolic` |
| Themes | `Beonux`; `Beonux-Dark` (overrides only what changes in Dusk: status art, emblems, file paper, folders, the silver tile); seven accent-preset themes (folders plus accent-coloured art), each with a `-Dark` twin; `Beonux-Mono`, `-Mono-Light`, `-Tinted`, `-Tinted-Light` |
| Files | 10,578 SVG files and 22,706 symlinks, 18 MB, no bitmaps |

Scope is beonux-first. Every non-brand name in the reference inventory is answered, except
the Cinnamon/Mint desktop names and GNOME games left out on purpose (`data/out-of-scope.json`).
So are all of beonux's own needs in `data/required-beonux.json`: privacy indicators, niri
actions, modern file types and devices. Brands are never redrawn: see
`docs/THIRD-PARTY-ICONS.md`, `docs/PLATED-APPS.md` and `BRANDS.md`. Details are in
`docs/COVERAGE.md`.

## Use

```sh
make venv       # .venv with picosvg (outlines the symbolic icons)
make            # lint, test, build every theme, refresh docs/COVERAGE.md
make gtk        # real GTK 3: lookups, plain and status symbolic recolouring
make sheets     # SVG contact sheets on Porcelain and Dusk, in docs/sheets/
make context    # icons in a mock bar, dock, Settings sidebar and 16 px file list (WALLPAPER_LIGHT/_DARK)
make install    # copy themes/ to ~/.local/share/icons
make cache      # gtk-update-icon-cache for each theme
```

Python 3.12+ with picosvg (pinned in `requirements.txt`). `make gtk` uses the system Python
with PyGObject. `rsvg-convert` and `magick` are only needed for the PNG review sheets
(`tools/sheet.py`).

## Checks

`make test` holds every build to the Design System:

- tile and rim geometry and the 48-sample outline;
- hue spacing;
- glyph rules (≤ 12 strokes, on the grid);
- valid SVG from every renderer;
- symbolics free of hard-coded colour, and outlined with their status class;
- status colours at 3:1 on both themes' cards;
- white at 3:1 on every emblem and badge;
- no drawing shipped twice;
- tiles only in `apps` and `categories`;
- every name in `data/required-beonux.json`, and every non-brand reference name, resolves;
- every accent preset's accent holds 4.5:1 on both themes' cards;
- the logo icons carry the brand kit's outline exactly, in beonux Black and White only.

## Layout

- `beonux_icons/geometry.py`: the superellipse, 48 Catmull-Rom samples.
- `beonux_icons/palette.py`: Design System tokens and derived colours (accent-preset folders, deepened badge fills, Dusk overrides).
- `beonux_icons/render.py`: the ceramic, badge, device, emblem, mono, folder, document, symbolic and status renderers.
- `beonux_icons/outline.py`: stroke-to-outline for `-symbolic` icons, adding the GTK status classes.
- `beonux_icons/brand.py` and `brand/logo/`: `start-here` and `distributor-logo` from the brand kit's files, framed, never redrawn (see `brand/README.md` and `TRADEMARK.md`).
- `beonux_icons/glyphs/`: the drawings. `core.py` holds the Design System's own masters.
- `beonux_icons/catalog/`: which names exist and how each is drawn. Areas: core, actions, status, apps, files.
- `beonux_icons/build.py`: writes `themes/`.
- `docs/GLYPH-BRIEF.md`: the drawing rules. `docs/DESIGN-DELTA.md`: what is still only here, and open decisions.

## Licence

Copyright © 2026 Sebastien Rousseau. All rights reserved (`LICENSE`): the themes may be
installed, used and redistributed unmodified with beonux; nothing may be modified or
redrawn without written permission. The beonux name, logo and icons are trademarks
(`TRADEMARK.md`). Every drawing is original to beonux. Reference icon sets supplied names only.
