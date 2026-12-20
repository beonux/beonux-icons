<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Web glyphs

The Symbols a website uses in its text and controls (menu, search,
close, arrows, chevrons, copy, share, feed, a cart, a chart, version
control), exported by `make web` to `build/web/glyphs/` for
cloudcdn.pro, with the [theme marks](THEME-MARKS.md). They serve every
site the owner runs, not only the static-site themes.

## Rules

- **One drawing, two uses** (AGENTS.md rule 7; Design Guidelines 0.0.4,
  Icons, p. 35, "One drawing, many names"). A web glyph is never drawn
  for the web: each name points at a catalogue icon
  (`beonux_icons/web_glyphs.py`), and the file is that icon's
  `-symbolic` drawing. A test checks the file is exactly what the
  catalogue renders.
- **A Symbol, not a tile** (p. 33 and p. 37, "Symbols"): the plain glyph
  on the 24-unit grid, stroke 1.5, round caps and joins, in
  `currentColor`, so it takes the colour of the text around it. No web
  file carries the squircle: it means "this opens an app", and a website
  is not one. `<name>.svg` is the full drawing at 24 px, so it keeps
  its detail at 24 px and above; `16/<name>.svg` is the hand-tuned
  `small=` layout (where a glyph has one) at 16 px, for 20 px and below.
- **Tier A only** (p. 37, "Third-party icons"): beonux's own metaphors.
  Reference icon themes gave names only. Social and platform marks
  (GitHub, X, LinkedIn, Bluesky, Mastodon, YouTube) are never in this
  set: sites use their owners' official assets, unmodified.
- **SVG only, inert** (AGENTS.md rule 4, SECURITY.md): `make web-check`
  scans every file.

## Using them

`currentColor` follows CSS `color` when the SVG is inline. As an `<img>`
the colour is not inherited; use the file as a CSS mask on an element
whose `background-color` is the text colour, or inline it.

Each file carries a `<title>` (the accessible name below). A glyph next
to a visible label is decoration: give it `aria-hidden="true"`.

## The set

`index.json` lists every glyph with its title, source icon, file and
16 px file (`file_16`). The glyphs move into the web icon family
(`icons/`, [STYLES.md](STYLES.md)) as their solid, duotone and flat
siblings are drawn; `glyphs/` keeps every name for v1. A glyph that has
moved carries the family name in its `family` field (`rss` is the
family's `newspaper`); both files draw the same paths. 17 have moved,
in family batch 2.

| Web name | Catalogue icon | Title |
| :--- | :--- | :--- |
| `menu` | `actions/open-menu` | Menu |
| `search` | `status/search` | Search |
| `close` | `actions/window-close` | Close |
| `arrow-up` | `actions/go-up` | Arrow up |
| `arrow-down` | `actions/go-down` | Arrow down |
| `arrow-left` | `actions/go-previous` | Arrow left |
| `arrow-right` | `actions/go-next` | Arrow right |
| `chevron-up` | `actions/pan-up` | Chevron up |
| `chevron-down` | `actions/pan-down` | Chevron down |
| `chevron-left` | `actions/pan-start` | Chevron left |
| `chevron-right` | `actions/pan-end` | Chevron right |
| `external-link` | `actions/external-link` | External link |
| `checkbox` | `actions/checkbox` | Checkbox |
| `checkbox-checked` | `actions/checkbox-checked` | Checkbox checked |
| `checkbox-mixed` | `actions/checkbox-mixed` | Checkbox mixed |
| `radio` | `actions/radio` | Radio |
| `radio-checked` | `actions/radio-checked` | Radio checked |
| `radio-mixed` | `actions/radio-mixed` | Radio mixed |
| `theme` | `status/appearance` | Theme |
| `light-mode` | `status/weather-clear` | Light mode |
| `dark-mode` | `status/weather-clear-night` | Dark mode |
| `language` | `actions/language` | Language |
| `copy` | `actions/edit-copy` | Copy |
| `share` | `actions/share` | Share |
| `send-to` | `actions/document-send` | Send to |
| `download` | `actions/document-save` | Download |
| `upload` | `actions/upload` | Upload |
| `export` | `actions/document-export` | Export |
| `import` | `actions/document-import` | Import |
| `heart` | `actions/heart` | Heart |
| `star` | `status/starred` | Star |
| `flag` | `actions/flag` | Flag |
| `completed` | `status/process-completed` | Completed |
| `user` | `apps/preferences-desktop-user` | User |
| `mail` | `apps/internet-mail` | Mail |
| `chat` | `actions/chat` | Chat |
| `rss` | `mimetypes/internet-feed` | Feed |
| `calendar` | `apps/calendar` | Calendar |
| `clock` | `apps/clock` | Clock |
| `map-marker` | `actions/mark-location` | Location |
| `lock` | `status/lock` | Lock |
| `key` | `apps/gnupg` | Key |
| `cart` | `actions/cart` | Cart |
| `payment-card` | `actions/payment-card` | Payment card |
| `chart-bar` | `actions/chart-bar` | Bar chart |
| `chart-line` | `actions/chart-line` | Line chart |
| `cloud` | `actions/cloud` | Cloud |
| `code` | `actions/code` | Code |
| `terminal` | `apps/kitty` | Terminal |
| `agent` | `status/agent` | Agent |
| `branch` | `actions/branch` | Branch |
| `commit` | `actions/commit` | Commit |
| `merge` | `actions/merge` | Merge |
| `pull-request` | `actions/pull-request` | Pull request |
| `fork` | `actions/fork` | Fork |

Every catalogue icon above also answers its freedesktop names in the
icon themes; the new ones (from `open-menu` to `agent`) are drawn in
`beonux_icons/glyphs/symbols_web.py` and registered in
`beonux_icons/catalog/symbols.py` with the names they answer in the
reference themes. `keyboard-brightness` is an OS indicator and is not in
the web set.

## Adding a glyph

1. Find the meaning in the catalogue. If beonux does not draw it, draw it
   in `glyphs/symbols_web.py` and register it in `catalog/symbols.py`
   (held to [GLYPH-BRIEF.md](GLYPH-BRIEF.md)), so the desktop gets it
   too.
2. Add the web name to `GLYPHS` in `beonux_icons/web_glyphs.py` and to
   the table above.
3. `make web`, look at the file at 16, 24, 32 and 64 px on light and dark
   grounds, then `make check`.
