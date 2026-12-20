<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Theme marks

Every theme of the static-site themes gallery has a logo: a beonux glyph
that says what the theme is for. The theme's keyword is its name, its URL
and the mark's meaning. The marks live in `beonux_icons/marks.py`; the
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
  in any mark, including `font`, which is a type cursor.
- **Closed shapes are glazed, open strokes are not** (p. 35).
- **Hand-tuned small sizes** (p. 35, "Sizes"): a mark that does not read
  at 16 px has a `small=` drawing, used at 24 and 16 px.
- **One drawing per meaning** (p. 35, and AGENTS.md rule 7): where beonux
  already draws the meaning, the mark points at that glyph (the Reuses
  column). A test checks it is the same object, and that a new drawing is
  not a copy of one in the catalogue.
- **The hue carries identity, the glyph carries meaning** (p. 34, "The
  hue map"). Hues follow GLYPH-BRIEF.md's table. Money and sport have no
  row there: banking takes green (trust and keys), fintech teal (transfer),
  payments, investment amber, accounting lime (maths, as the Calculator),
  gym green (health) and cycling teal (movement, the family of transfer).
  Marks that belong together never share a hue: gym and cycling are
  apart, as are ide and docs, which no longer share brackets either.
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

| Keyword | Title | Mark | Hue | Reuses |
| :--- | :--- | :--- | :--- | :--- |
| `manual` | Manual | an open book | blue | `apps/gnome-books` |
| `cli` | CLI | a prompt | neutral-dark | `apps/kitty` |
| `library` | Library | books on a shelf, one leaning | blue | new |
| `cryptography` | Cryptography | a key | green | `apps/gnupg` |
| `science` | Science | a flask | lime | `categories/applications-science` |
| `opensource` | Opensource | a branch that forks and joins | violet | `apps/gitg` |
| `ide` | IDE | angle brackets with a bar | violet | `apps/helix` |
| `app` | App | a 2 x 2 grid of apps | coral | `apps/beonux-apps` |
| `security` | Security | a shield and a check | green | `apps/beonux-security` |
| `platform` | Platform | three modules stacked on a base | neutral-mid | new |
| `api` | API | a plug | teal | `apps/extensions` |
| `ai` | AI | two sparkles | violet | new |
| `docs` | Docs | a page with index tabs | blue | new |
| `specification` | Specification | a sheet with a set-square | violet | new |
| `generator` | Generator | a bolt | amber | new |
| `saas` | SaaS | a cloud | teal | `actions/cloud` |
| `fintech` | Fintech | a wallet | teal | new |
| `payments` | Payments | a card | amber | `actions/payment-card` |
| `banking` | Banking | a bank: pediment and columns | green | new |
| `accounting` | Accounting | a calculator | lime | `apps/accessories-calculator` |
| `data` | Data | a database cylinder | teal | `mimetypes/x-office-database` |
| `dashboard` | Dashboard | a bar chart | neutral-dark | `mimetypes/x-office-chart` |
| `audio` | Audio | headphones | purple | `devices/audio-headphones` |
| `consulting` | Consulting | two speech bubbles | blue | `actions/chat` |
| `investment` | Investment | a rising line with an arrow | amber | new |
| `advisor` | Advisor | a compass | neutral-dark | new |
| `agency` | Agency | a briefcase | magenta | `categories/applications-office` |
| `portfolio` | Portfolio | a stack of pictures | magenta | `apps/gnome-photos` |
| `academic` | Academic | a mortarboard | lime | `categories/applications-education` |
| `research` | Research | a lens over a rising line | lime | new |
| `blog` | Blog | a pencil writing a line | magenta | new |
| `font` | Font | a type cursor | magenta | `apps/font-viewer` |
| `planner` | Planner | a calendar | amber | `apps/calendar` |
| `gym` | Gym | a dumbbell | green | new |
| `cycling` | Cycling | a bicycle | teal | new |
| `product` | Product | a box | coral | `apps/system-software-package-manager` |
| `ecommerce` | Ecommerce | a shopping bag | coral | `apps/system-software-install` |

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
   `python3 -m tools.sheet marks <out.png>` also shows the glyph at 96, 32
   and 16 px and the Symbols on both grounds.
4. `make check`.
