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
- **Theme marks on the web.** The static-site themes' logos
  ([THEME-MARKS.md](THEME-MARKS.md)) apply the Icons rules to a website:
  no tile, because the squircle means "this opens an app". The header logo
  is the Symbol in `text-primary`; the favicon and icon are the plain
  glyph in the mark's hue, walked to 4.5:1 on each theme's card. Each
  switches between Porcelain and Dusk with `prefers-color-scheme`, as the
  brand's `favicon.svg` does. The Design System has no web-icon recipe for
  anything but the beonux logo; this one should be recorded there.
- **Web glyphs.** Catalogue Symbols exported for websites in
  `currentColor`, the 24 px drawing, no tile ([WEB-GLYPHS.md](WEB-GLYPHS.md)).
  The Design System's Symbols rules cover them; the export is not recorded
  there yet.
- **The agent Symbol's geometry.** `agent` was measured from the Symbols
  sheet render (p. 37), not taken from a Design System source file; replace
  it with the master when the Design System publishes one.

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
