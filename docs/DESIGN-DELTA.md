# Design delta: this generator and the Design System

The sources are the [Beonux Design Guidelines 0.0.4](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-design-guidelines-0.0.4.pdf) (Icons, Icon theme, Token reference, the
Icon name reference) and the [Beonux Build Workbook 0.0.2](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-build-workbook-0.0.2.pdf) (Build the icon themes). Checked
against them on 2026-12-19: the tile, sheen, rim, glyph, glaze and shadow numbers, the hand-tuned 16, 24
and 32 px sizes, the Symbol strokes, the build checks, the theme names and fallbacks, and every name in
the Icon name reference (`tests/test_guide_names.py`). What still differs is listed below.

The Beonux Design System's Iconography section now records the tiers, recipes and
tokens this generator uses (updated 2026-12-18: tiers, Settings badges, devices, documents,
emblems, outlined Symbols with GTK status classes, third-party icons; tokens
`ceramic-lime-*`, `ceramic-purple-*`, `paper-*`, and Dusk values for `ceramic-settings-*`
and `folder-*`). This file keeps what is still not in the Design System, and the places
where its own masters break its rules.

## Still only here

- **Golden app tiles.** Owner decision 2026-12-27: the golden ratio decides every size. The
  tile stays 108 of 128 units with a margin of 10, its fifth golden step. The drawing's box
  grows from 62.4 to 66.7, its first golden step (`app_tile` in `proofs/`). The 16 and 24 px
  sizes keep their larger drawing. The next edition should carry these numbers.
- **Accent preset folders.** `palette.folder_colours()` derives folder colours for each
  `accent-preset-*` in OKLCH (hue rotated, chroma scaled, lightness offsets kept). The Design
  System states the rule; the derived values are not tokens. `beonux-<preset>` themes change only
  the folders, each with a `-Dark` twin.
- **Symbols also answer their plain name.** `edit-copy` is the `edit-copy` Symbol in
  `text-primary`, for GTK 3 toolbars that ask for non-symbolic names.
- **One drawing for both themes.** `document-save` (every size) and `printer` (16 and 24 px) are
  one file in Porcelain and Dusk: an accent line, `#4A4EB0`, with a light edge, `#F1F0F8`.
  GNOME's print window keeps the icons it started with when the theme changes, so a theme's own
  text colour disappears there. No single colour reaches 3:1 on every row of both themes (the
  best found reaches 2.8), and a tile would break the rule that a squircle opens something. Proposed
  2026-12-28; the owner's decision is open.
- **No "info" colour.** Information and question dialogs use `text-primary`.
- **Open folder.** Used for `folder-open` and `folder-drag-accept`.
- **Pixel fitting.** Symbols at 16 and 24 px move each straight stroke by up to half a pixel
  onto a pixel centre (`beonux_icons/fit.py`). The stroke weights stay the Design System's.
- **Dusk light rim.** A tile, Mono tile or Settings badge whose base reads below 1.5:1 on the
  Dusk card gets a rim that is light all round (white 34%, 14%, 18%) in place of the
  light-to-dark rim, because its shadow and dark lower edge vanish on a dark surface. Today
  that is the Terminal tile (1.04:1), the Appearance badge and the Mono and Tinted tiles
  (1.30:1). `palette.SILHOUETTE` and `render.DUSK_RIM`; the values must reach `tokens.json`.
- **Theme marks on the web.** The static-site themes' logos
  ([THEME-MARKS.md](THEME-MARKS.md)) apply the Icons rules to a website:
  no tile, because the squircle means "this opens an app". The header logo
  is the Symbol in `text-primary`; the favicon and icon are the plain
  glyph in the mark's hue, walked to 4.5:1 on each theme's card. Each
  switches between Porcelain and Dusk with `prefers-color-scheme`, as the
  brand's `favicon.svg` does. The Design System has no web-icon recipe for
  anything but the Beonux logo; this one should be recorded there.
- **Two hue families for the marks only.** Owner decisions 2026-12-20:
  the security mark is red, `#E23B4E` to `#A81F33` (OKLCH hue about 20,
  clear of coral at 34 and magenta at 356), and the portfolio mark is
  antique gold, `#C89721` to `#946A0C` (hue about 84, darker and less
  saturated than amber at 78). Neither is a Ceramic tile hue, so neither
  is in `palette.CERAMIC` or bound by the 18-degree tile spacing; they
  live in `marks.WEB_HUES`, walked to 4.5:1 like every mark ink. The
  next edition should carry them if they become tile hues.
- **Web glyphs.** Catalogue Symbols exported for websites in
  `currentColor`, no tile ([WEB-GLYPHS.md](WEB-GLYPHS.md)). The main file is
  the full drawing at 24 px, so it keeps its detail at 24 px and above; the
  hand-tuned small drawing ships only in the 16 px file, for 20 px and below.
  On the desktop the small drawing still serves 24 px (p. 35, "Sizes"); a web
  file is scaled by the page, so it cannot rely on it. The Design System's
  Symbols rules cover them; the export is not recorded there yet.
- **The web icon family: solid, duotone and flat.** Owner decision
  2026-12-20 ([ADR 0007](adr/0007-web-family-styles.md),
  [STYLES.md](STYLES.md)). The Design System defines only the line Symbol
  (p. 37: no fills but small dots and solid halves). Each meaning of the web
  family also has a hand-drawn solid (filled, 2-unit knock-outs), duotone (the
  line over a tone in `currentColor` at 0.3) and flat (the hue's two Ceramic
  stops, walked to 3:1 on one card each; no outline, plate or gradient). This
  is an owner-granted exception to "one drawing per meaning" (p. 35): the
  three are siblings of the one line drawing, held to its silhouette and
  metaphor, not second drawings. The next edition should carry the four
  recipes, the tone opacity and the flat inks.
- **A currency sign as a glyph.** The owner asked for a pound sign for the
  accounting site theme (2026-12-20), so `currency-gbp` draws the sterling
  sign itself, in two strokes Beonux drew. The Design Guidelines' "no text,
  letters or numbers" (GLYPH-BRIEF.md, Content) does not name currency
  signs; this reads them as symbols, not text. Letters and digits stay out.
  Owner decision 2026-12-20: currency signs are allowed. The rule is now in
  [GLYPH-BRIEF.md](GLYPH-BRIEF.md) and [Symbols](guidelines/symbols.md);
  the next edition of the Design Guidelines should carry it.
- **Quotation marks as a glyph.** The academic site theme needs a quote
  (2026-12-20), so `quote` draws a pair of opening quotation marks,
  read as a symbol like the pound sign, not as text. Drawn as open loops
  they read as the digit 66, so each head is filled: a ring of radius 2
  over a dot of the small-dot radius (1.4), a solid head of radius 2.75,
  larger than the Symbols rule's small dots (Icons, "Symbols", p. 37),
  so the pair carries its neighbours' weight. Owner decision 2026-12-20:
  punctuation is allowed, and a punctuation mark's head may be filled up to
  a radius of 2.75. The rule is now in [GLYPH-BRIEF.md](GLYPH-BRIEF.md) and
  [Symbols](guidelines/symbols.md); the next edition of the Design
  Guidelines should carry it.
- **The agent Symbol's geometry.** `agent` was measured from the Symbols
  sheet render (p. 37), not taken from a Design System source file; replace
  it with the master when the Design System publishes one.

- **Ceramic ink.** Owner decision 2026-12-19, kept against the Design Guidelines 0.0.4: every
  Ceramic glyph reaches 3:1 on both stops of its tile, as the guide's own Accessibility rule asks
  of symbols. The guide's hue map gives every tile but Settings a white glyph, with green
  `#2DB37A` to `#157A4E` and teal `#1FB5C4` to `#0E7F8C`; white on amber is about 2:1. The next
  edition should carry these values. Amber and lime keep their hues and take the `#2A303C` ink; green becomes
  `#1CA971` to `#007146` and teal `#00A2B1` to `#006D7A` (OKLCH lightness -0.03 and -0.06),
  with white ink. `palette.CERAMIC`, held by `tests/test_ceramic_ink.py`; the values must
  reach `tokens.json`.

- **Flags.** Added 2026-12-20 at the owner's request, for language selectors
  ([docs/FLAGS.md](FLAGS.md), [ADR 0006](adr/0006-world-flags.md)). The Design System has
  no flag shape. The owner decided on 2026-12-20 that every flag is a circle composed on the
  golden ratio: a 22-unit circle at the centre of the 24-unit grid (the outer edge of a
  stroked 20-unit circle keyline is 21.5), clipped, with a 0.5-unit inner rim in `#808080`
  at 40%, the same in Porcelain and Dusk; every emblem sized R/phi^k (k = 1 to 4) and centred
  on the centre or a golden position; no band narrower than R/phi^4. Flags are filed in the
  International context (`intl/flag-<code>`). The Guidelines' "don't use flags to stand for
  languages" (Writing inclusively) is kept by the usage rule in docs/FLAGS.md: the label is
  the language in its own name, and the flag is a decorative cue for a region only. The next
  edition should carry the shape, the golden ladder, the rim values and that rule.

## Places where the Design System's own masters break a rule

These are recorded here, not changed: the masters are the reference.

- The Hardware glyph has 14 strokes, more than the 12-stroke rule (12 pins, a body and a
  core). The tests exempt the canonical masters.
- The Beonux repo's `scripts/generate-icons.py` uses ceramic values that differ from the
  Design System's Hue map (for example Settings is `#7d8696` there, `#E9ECF1` in the Design
  System) and a 4-cubic squircle where the Design System specifies 48 Catmull-Rom samples. This
  generator follows the Design System, so its output differs from what that script installs.

## Brands

Third-party products, `web-*` sites and distro marks are not drawn. See
`docs/THIRD-PARTY-ICONS.md`, `docs/PLATED-APPS.md` and `BRANDS.md`.
