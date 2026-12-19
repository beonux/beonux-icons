# Design delta: this generator and the Design System

The beonux Design System's Iconography section now records the tiers, recipes and
tokens this generator uses (updated 2026-12-18: tiers, Settings badges, devices, documents,
emblems, outlined Symbols with GTK status classes, third-party icons; tokens
`ceramic-lime-*`, `ceramic-purple-*`, `paper-*`, and Dusk values for `ceramic-settings-*`
and `folder-*`). This file keeps what is still not in the Design System, and the places
where its own masters break its rules.

## Still only here

- **Accent preset folders.** `palette.folder_colours()` derives folder colours for each
  `accent-preset-*` in OKLCH (hue rotated, chroma scaled, lightness offsets kept). The Design
  System states the rule; the derived values are not tokens. `Beonux-<Preset>` themes change only
  the folders, each with a `-Dark` twin.
- **Symbols also answer their plain name.** `edit-copy` is the `edit-copy` Symbol in
  `text-primary`, for GTK 3 toolbars that ask for non-symbolic names.
- **No "info" colour.** Information and question dialogs use `text-primary`.
- **Open folder.** Used for `folder-open` and `folder-drag-accept`.
- **Pixel fitting.** Symbols at 16 and 24 px move each straight stroke by up to half a pixel
  onto a pixel centre (`beonux_icons/fit.py`). The stroke weights stay the Design System's.
- **Dusk light rim.** A tile, Mono tile or Settings badge whose base reads below 1.5:1 on the
  Dusk card gets a rim that is light all round (white 34%, 14%, 18%) in place of the
  light-to-dark rim, because its shadow and dark lower edge vanish on a dark surface. Today
  that is the Terminal tile (1.04:1), the Appearance badge and the Mono and Tinted tiles
  (1.30:1). `palette.SILHOUETTE` and `render.DUSK_RIM`; the values must reach `tokens.json`.

- **Ceramic ink.** Owner decision 2026-12-19: every Ceramic glyph reaches 3:1 on both stops
  of its tile. Amber and lime keep their hues and take the `#2A303C` ink; green becomes
  `#1CA971` to `#007146` and teal `#00A2B1` to `#006D7A` (OKLCH lightness -0.03 and -0.06),
  with white ink. `palette.CERAMIC`, held by `tests/test_ceramic_ink.py`; the values must
  reach `tokens.json`.

## Open decisions for the owner

- **Logo.** `start-here` and the About and greeter marks need the beonux logo. The Design
  System says not to draw a placeholder, so `start-here` is left to fall back.

## Places where the Design System's own masters break a rule

These are recorded here, not changed: the masters are the reference.

- The Hardware glyph has 14 strokes, more than the 12-stroke rule (12 pins, a body and a
  core). The tests exempt the canonical masters.
- The beonux repo's `scripts/generate-icons.py` uses ceramic values that differ from the
  Design System's Hue map (for example Settings is `#7d8696` there, `#E9ECF1` in the Design
  System) and a 4-cubic squircle where the Design System specifies 48 Catmull-Rom samples. This
  generator follows the Design System, so its output differs from what that script installs.

## Brands

Third-party products, `web-*` sites and distro marks are not drawn. See
`docs/THIRD-PARTY-ICONS.md`, `docs/PLATED-APPS.md` and `BRANDS.md`.
