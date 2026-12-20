<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Theme marks

Every theme of the static-site themes gallery has a logo: a beonux glyph
that says what the theme is for. The theme's keyword is its name, its URL,
its sample brand and the mark's meaning. Because the sample brand is just
the theme's name, the mark has to say specifically what the theme is
for: a waveform for audio, not headphones; a terminal window with its
cursor for CLI, not a bare prompt (owner decision, 2026-12-20). The marks live in `beonux_icons/marks.py`; the
drawings beonux did not already have are in
`beonux_icons/glyphs/marks_ssg.py`. `make web` exports them
([the web subset](#the-web-subset)); they are not part of the freedesktop
themes, because a website is not an app on the computer.

## Rules

The marks follow the beonux Design Guidelines 0.0.4, Icons section, and
[GLYPH-BRIEF.md](GLYPH-BRIEF.md):

- **Tier A, beonux originals** (p. 37, "Third-party icons"): every mark is
  drawn by beonux. No outside artwork, no traced icon theme, no product or
  brand mark.
- **The 24-unit grid and its keylines** (p. 35, "Drawing glyphs"): a
  20-unit circle, an 18-unit square, 16 x 20 portrait or 20 x 16
  landscape, each mark the weight of the shield. Coordinates on 0.5 steps
  where a stroke runs straight; round caps and joins.
- **One idea, at most 12 strokes, no text** (p. 35). There are no letters
  in any mark, including `font`, which is an em square with its guides
  and a text cursor.
- **Closed shapes are glazed, open strokes are not** (p. 35).
- **Hand-tuned small sizes** (p. 35, "Sizes"): a mark that does not read
  at 16 px has a `small=` drawing, used at 24 and 16 px.
- **One drawing per meaning** (p. 35, and AGENTS.md rule 7): where beonux
  already draws the meaning, the mark points at that glyph (the Reuses
  column). A test checks it is the same object, and that a new drawing is
  not a copy of one in the catalogue.
- **The hue carries identity, the glyph carries meaning** (p. 34, "The
  hue map"). Hues follow GLYPH-BRIEF.md's table where it has a row.
  Money and sport have none: accounting and investment take green (money,
  growth), banking blue (trust), payments amber, club coral (play and
  energy, the family of games). Two families exist only for the marks
  (`marks.WEB_HUES`, docs/DESIGN-DELTA.md): **red** for security (owner
  rule) and **gold**, antique gold `#C89721`, for portfolio (owner
  direction). Neighbours in the gallery's order never share a hue, and a
  test holds it.
- **No tile on the web** (p. 33: the squircle means "this opens an
  app", and only things you launch sit on one): a website is not an app,
  so every file is the plain glyph. The header logo sits in text, so it
  takes the text colour (`text-primary`, p. 33, "What changes between
  them", and p. 38, "Do and don't"). The favicon and icon carry the hue
  (p. 34), as a single colour: the hue's deep stop darkened, or its top
  stop lightened, until it reaches 4.5:1 on the Porcelain or Dusk card,
  the bar for a coloured glyph (Tokens, `accent`, p. 211). That keeps at
  least 3:1 on the usual light and dark browser tab bars. A test holds
  every hue to it and checks no web file carries the tile.
- **SVG only** (AGENTS.md rule 4). PNG renders are for private review.

## The marks

The `ssg-` namespace keeps every mark's name clear of the icon theme's
names; a test checks there is no collision.

| Keyword | Title | Mark | Hue | Inks (light, dark) | Reuses |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `academic` | Academic | a mortarboard over an open book | lime | `#458102`, `#86C23F` | new |
| `accounting` | Accounting | a column of figures with a double-ruled total | green | `#007146`, `#1CA971` | new |
| `advisor` | Advisor | a signpost pointing two ways | neutral-dark | `#12151C`, `#7C8391` | new |
| `ai` | AI | a processor die with a sparkle | violet | `#4C37C0`, `#806EF7` | new |
| `app` | App | a phone with a grid of apps | coral | `#C23A22`, `#F2694B` | new |
| `audio` | Audio | a sound waveform | purple | `#7632B0`, `#B266E6` | `mimetypes/audio-x-generic` |
| `banking` | Banking | a bank: pediment, four columns, two steps | blue | `#1A5CC2`, `#3A8DF5` | new |
| `blog` | Blog | a quill over the line it writes | magenta | `#962A5A`, `#D2558C` | new |
| `cli` | CLI | a terminal window with a prompt and a cursor | teal | `#006D7A`, `#00A2B1` | new |
| `club` | Club | a club roundel with a star | coral | `#C23A22`, `#F2694B` | new |
| `consulting` | Consulting | an expert with a speech bubble | blue | `#1A5CC2`, `#3A8DF5` | new |
| `dashboard` | Dashboard | a console of panels: sidebar, trend and bars | neutral-dark | `#12151C`, `#7C8391` | new |
| `data` | Data | a scatter of points on axes | teal | `#006D7A`, `#00A2B1` | new |
| `docs` | Docs | an open manual with a search lens | blue | `#1A5CC2`, `#3A8DF5` | new |
| `ecommerce` | Ecommerce | a shopfront with an awning | coral | `#C23A22`, `#F2694B` | new |
| `font` | Font | an em square with its guides and a text cursor | magenta | `#962A5A`, `#D2558C` | new |
| `generator` | Generator | a stack of pages struck by a bolt | amber | `#A56300`, `#F5B23A` | new |
| `ide` | IDE | an editor window with a gutter and indented code | violet | `#4C37C0`, `#806EF7` | new |
| `investment` | Investment | three rising candlesticks | green | `#007146`, `#1CA971` | new |
| `opensource` | Opensource | code brackets round a heart | violet | `#4C37C0`, `#806EF7` | new |
| `payments` | Payments | a card with contactless waves | amber | `#A56300`, `#F5B23A` | new |
| `planner` | Planner | a calendar with a day ticked off | blue | `#1A5CC2`, `#3A8DF5` | new |
| `platform` | Platform | a hub with four services plugged in | neutral-mid | `#434C5A`, `#778292` | new |
| `portfolio` | Portfolio | a gallery wall with a starred frame | gold | `#946A0C`, `#C89721` | new |
| `product` | Product | a rocket at launch | coral | `#C23A22`, `#F2694B` | new |
| `research` | Research | a microscope | lime | `#458102`, `#86C23F` | new |
| `saas` | SaaS | a cloud with a renewal loop | teal | `#006D7A`, `#00A2B1` | new |
| `science` | Science | an atom | lime | `#458102`, `#86C23F` | new |
| `security` | Security | a shield and a check | red | `#A81F33`, `#E94354` | `apps/beonux-security` |
| `specification` | Specification | a sheet with its dimension lines | violet | `#4C37C0`, `#806EF7` | new |

Retired with their themes on 2026-12-20: `manual`, `library`,
`cryptography`, `api`, `fintech`, `agency`, `gym` and `cycling`
(`club` replaces the last two). Their catalogue glyphs stay where the
catalogue uses them; the drawings only the marks used are gone.

## The web subset

`make web` writes `build/web/ssg-themes/` (not committed). Per keyword:

| File | Use |
| :--- | :--- |
| `<keyword>.svg` | Header logo: the Symbol in `text-primary`, Porcelain `#2A2320` or Dusk `#F1F0F8` by the reader's `prefers-color-scheme` |
| `<keyword>-light.svg` | The header logo fixed for a light page |
| `<keyword>-dark.svg` | The header logo fixed for a dark page |
| `<keyword>-symbolic.svg` | The Symbol in `currentColor`, for inline SVG that follows the page's own theme switch |
| `<keyword>-favicon.svg` | Browser tab: the hand-tuned 16 px drawing in the mark's hue, deep on a light tab and light on a dark one (`prefers-color-scheme`) |
| `<keyword>-icon.svg` | Touch and large icon: the full drawing in its hue, switching the same way |

`index.json` lists every mark with its title, hue, the two hue inks,
meaning and files.
`make web-check` exports the subset and scans it with the inert-SVG check;
`make check` runs it. The subset is published to cloudcdn.pro by the
owner (AGENTS.md rule 6); nothing here uploads it.

## Adding a mark

1. Reuse a catalogue glyph when beonux already draws the meaning; draw in
   `glyphs/marks_ssg.py` only when it does not.
2. Add the keyword to `SSG` in `marks.py`, to `THEMES` in
   `tests/test_marks.py` and to the table above.
3. Look at it: `make web` and open the files on light and dark grounds;
   `python3 -m tools.sheet marks <out.png>` also shows the drawing at 96,
   32 and 16 px and the Symbols on both grounds. Check it reads as its
   theme at 16 px, and draw a `small=` version when it does not.
4. `make check`.
