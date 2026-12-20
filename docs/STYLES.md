<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Web icon family: line, solid, duotone and flat

The beonux web icon family is every meaning a website needs, in four
styles, published to cloudcdn.pro as clean SVG. It is built the way the
Build Workbook 0.0.2 builds the icon themes ("Build the icon themes",
p. 21): a fixed anatomy per style, a generator, and build checks that
run on every build. The styles are the owner's decision of 2026-12-20
([ADR 0007](adr/0007-web-family-styles.md)); the Design Guidelines 0.0.4
define only the line style (Icons, "Symbols", p. 37), so the other three
are recorded in [DESIGN-DELTA.md](DESIGN-DELTA.md) for the next edition.

Code: `beonux_icons/family/` (the model, the renderers, the export and
one module per batch of drawings). Review page:
`python3 -m tools.family_sheet <out.html>`.

## One meaning, four drawings

A meaning has one canonical drawing: the catalogue Symbol on the 24-unit
grid (AGENTS.md rule 7). The solid, duotone and flat styles are its
siblings, each drawn by hand on the same grid, on the line drawing's
silhouette and metaphor. They are the one exception to "one drawing per
meaning": a sibling may never carry a different idea, and the build
checks it stays on the line drawing's silhouette. A meaning enters the
family only when all four exist.

## Anatomy

### Grid, shared by every style

| Element | Specification |
| :--- | :--- |
| Canvas | 24 x 24 units, `viewBox="0 0 24 24"`; files at 24 px and 16 px |
| Live area | 3 to 21 on both axes; a 2-unit stroke's cap may reach 22 |
| Keylines | 20-unit circle, 18-unit square, 16 x 20 portrait, 20 x 16 landscape; every meaning the weight of the shield |
| Corners | radius 2 to 2.5 for bodies, 1 to 1.6 for small parts, 0.8 for tiny ones; round caps and joins always |
| Content | one idea, no text, letters, digits or logos; beonux's own metaphors |
| Pixel fitting | at 24 and 16 px, straight strokes snap to pixel centres (line, duotone) and straight edges to pixel edges (solid, flat) |

### Line

| Element | Specification |
| :--- | :--- |
| Source | the catalogue Symbol, full drawing; the hand-tuned `small=` drawing only in the 16 px file |
| Stroke | 1.5 units at 24 px; 1.25 px at 16 px (1.875 units) |
| Caps and joins | round |
| Fills | none, except small dots (radius 1.4 or less) and solid halves |
| Colour | `currentColor` |

### Solid

| Element | Specification |
| :--- | :--- |
| Construction | closed bodies filled; open strokes at 2 units, outlined; knock-outs subtracted; one `<path>` |
| Bodies | on whole units where straight, so edges are crisp at 24 px; up to 0.75 units inside the line's outer edge, because a filled shape looks larger than an outline of the same size |
| Polygons | drawn 1 unit small and stroked at 2 units, so corners round like the line style's |
| Knock-outs | 2 units wide, centred on whole units; at least 1 unit of solid either side; no piece left under 0.75 units |
| Colour | `currentColor`, `fill-rule="evenodd"` |

### Duotone

| Element | Specification |
| :--- | :--- |
| Construction | the line style, unchanged, over its tone |
| Tone | closed shapes on the object's main surface (the screen, the page, the glass), under the strokes, within the line's bounding box |
| Colour | one colour: `currentColor`, the tone in a `<g class="bx-tone" opacity="0.3">` |

Why one colour and not two tokens: the file then follows the text colour
everywhere (inline, CSS mask, dark mode) with no setup; it keeps the
Design Guidelines' "no second colour in a glyph" (Icons, "Do and don't",
p. 38); and a CSS mask keeps the tone as a lighter alpha, where a
two-colour file would collapse to one. A page that wants a second colour
restyles `.bx-tone` (`fill: var(--accent); opacity: 1`) in its own CSS.
0.3 reads at 16 px on both surfaces; the Ceramic glaze's 0.18 does not.

### Flat

| Element | Specification |
| :--- | :--- |
| Construction | as solid, in two colours: bodies and `soft` strokes in the top stop, details and `line` strokes in the deep stop |
| What goes deep | what carries the meaning (a check, a needle, an iris) and what sits behind or below (the back page, the stand) |
| Hue | one hue family per meaning, by the hue map ([GLYPH-BRIEF.md](GLYPH-BRIEF.md)); not `neutral-dark` or `neutral-light`, whose stops vanish on one surface |
| Inks | the Ceramic top stop, lightened in OKLCH to 3:1 on the Dusk card; the bottom stop, darkened to 3:1 on the Porcelain card |
| Never | an outline, a plate or tile, a gradient, sheen, glaze or shadow, a `tone-*` colour |

| Hue | Top | Deep |
| :--- | :--- | :--- |
| `neutral-mid` | `#6B7686` | `#434C5A` |
| `coral` | `#F2694B` | `#C23A22` |
| `amber` | `#F5B23A` | `#C68106` |
| `green` | `#1CA971` | `#007146` |
| `teal` | `#00A2B1` | `#006D7A` |
| `blue` | `#3A8DF5` | `#1A5CC2` |
| `violet` | `#7A68F0` | `#4C37C0` |
| `magenta` | `#D2558C` | `#962A5A` |
| `lime` | `#86C23F` | `#4E8A16` |
| `purple` | `#B266E6` | `#7632B0` |

### Sizes

| File | Use | Rule |
| :--- | :--- | :--- |
| `<style>/<name>.svg` | 24 px and up; scales cleanly to any size | the full drawing, fitted at 24 px |
| `<style>/16/<name>.svg` | 20 px and below | the hand-tuned small drawing where the meaning has one, fitted at 16 px |

## On cloudcdn.pro

`make web` writes `build/web/icons/`, published by the owner to
`https://cloudcdn.pro/beonux-icons/v1/icons/` (AGENTS.md rule 6):

| Path | What |
| :--- | :--- |
| `icons/<style>/<name>.svg` | one meaning in one style, 24 px |
| `icons/<style>/16/<name>.svg` | the same at 16 px |
| `icons/sprite/<style>.svg`, `icons/sprite/<style>-16.svg` | every meaning as `<symbol id="bx-<name>">` |
| `icons/index.json` | every meaning: name, title, category, hue, catalogue source, aliases, version, files |

Names are kebab-case, base noun first (`search-check`, `eye-off`).
Other names a meaning answers (Lucide-style ones such as `building-2`,
`triangle-alert`, `refresh-cw`) are `aliases` in `index.json`, never
second files. `glyphs/` keeps its 55 names for v1, and each moves into
`icons/` when its siblings are drawn: the meaning keeps the glyph's
catalogue drawing, so its line files draw the same paths (a build
check), and `glyphs/index.json` names it in the glyph's `family` field.

Use inline SVG for interface icons, so `currentColor` follows the text; a
CSS mask (`mask: url(...) center/contain no-repeat; background:
currentColor`) where inlining is not possible; `<img>` only for flat
files. Give an icon next to a visible label `aria-hidden="true"`.

## Work

| Type | Work | Where |
| :--- | :--- | :--- |
| CREATE | The family model: a meaning, its catalogue source and three hand-drawn siblings | `beonux_icons/family/model.py` |
| CREATE | Renderers for line, solid, duotone and flat at 24 and 16 px, path booleans through picosvg | `beonux_icons/family/render.py` |
| CREATE | Export of every style, size, sprite and `index.json` | `beonux_icons/family/web.py`, `make web` |
| CREATE | One module per batch of drawings | `beonux_icons/family/batch01.py`, ... |
| CREATE | The live-SVG review page | `tools/family_sheet.py` |
| MODIFY | Web glyphs: the full drawing at 24 px, the small one in `glyphs/16/` | `beonux_icons/web_glyphs.py` |

## Build checks (all automatic)

`make check` runs them (`tests/test_family.py`, `make web-check`):

- Every meaning has all four styles, at 24 and 16 px, in its sprite and
  in `index.json`, and nothing else is exported
- The line style is exactly the catalogue Symbol; the 24 px file is the
  full drawing, the 16 px file the hand-tuned one
- A web glyph that moved into the family draws the same paths in its
  line files as in `glyphs/`
- The duotone is the line style plus its tone, at 0.3
- Every sibling stays within 1 unit of the line drawing's outer edge;
  solid and flat fill it to within 1.5 units
- No knock-out leaves a piece under 0.75 units
- No hard-coded colour in line, solid or duotone; flat uses only its
  hue's two inks, each holding 3:1 on one card
- No tile, plate or gradient in any file
- No two meanings share a drawing in any style
- Names and aliases are unique, kebab-case, and the catalogue source
  resolves
- Every file is inert (`scripts/check_svgs.py --web`)
- Review: the batch's page at 16, 24, 32, 48 and 160 px on Porcelain and
  Dusk, looked at before the batch is called done

## The family

Batch 1, the audit's P0 meanings: 16 new drawings, then 8 the catalogue
already drew.

| Name | Title | Line drawing | Hue |
| :--- | :--- | :--- | :--- |
| `activity` | Activity | `actions/activity` | green |
| `arrow-left-right` | Transfer | `actions/arrow-left-right` | teal |
| `audio-lines` | Audio | `actions/audio-lines` | purple |
| `banknote` | Banknote | `actions/banknote` | green |
| `feather` | Feather | `actions/feather` | magenta |
| `files` | Files | `actions/files` | blue |
| `lightbulb` | Idea | `actions/lightbulb` | amber |
| `list-checks` | Checklist | `actions/list-checks` | blue |
| `monitor-smartphone` | Responsive | `actions/monitor-smartphone` | neutral-mid |
| `search-check` | Verified search | `actions/search-check` | blue |
| `store` | Store | `actions/store` | coral |
| `building` | Organisation | `actions/building` | neutral-mid |
| `thumbs-up` | Helpful | `actions/thumbs-up` | green |
| `thumbs-down` | Not helpful | `actions/thumbs-down` | coral |
| `wrench` | Configure | `actions/wrench` | neutral-mid |
| `helmet` | Helmet | `actions/helmet` | teal |
| `monitor` | Monitor | `devices/video-display` | neutral-mid |
| `send` | Send | `actions/mail-send` | blue |
| `refresh` | Refresh | `actions/view-refresh` | teal |
| `shield-check` | Protected | `apps/beonux-security` | green |
| `alert` | Warning | `status/dialog-warning` | amber |
| `house` | Home | `actions/go-home` | blue |
| `eye` | Show | `actions/view-reveal` | violet |
| `eye-off` | Hide | `actions/view-conceal` | violet |

Batch 2, the audit's remaining P0 meanings with seven or more uses on
the owner's sites, by usage count: 17 web glyphs moving into the family
(`glyphs/rss.svg` is `newspaper`), 3 new drawings (`bank`, `file-text`
and `shield`), and 4 the catalogue already drew.

| Name | Title | Line drawing | Hue |
| :--- | :--- | :--- | :--- |
| `search` | Search | `status/search` | blue |
| `dark-mode` | Dark mode | `status/weather-clear-night` | amber |
| `light-mode` | Light mode | `status/weather-clear` | amber |
| `menu` | Menu | `actions/open-menu` | neutral-mid |
| `chevron-down` | Chevron down | `actions/pan-down` | neutral-mid |
| `close` | Close | `actions/window-close` | neutral-mid |
| `newspaper` | News | `mimetypes/internet-feed` | blue |
| `language` | Language | `actions/language` | blue |
| `bank` | Bank | `actions/bank` | green |
| `code` | Code | `actions/code` | violet |
| `chat` | Chat | `actions/chat` | blue |
| `globe` | Globe | `apps/internet-web-browser` | teal |
| `terminal` | Terminal | `apps/kitty` | violet |
| `file-text` | Text file | `actions/file-text` | blue |
| `completed` | Completed | `status/process-completed` | green |
| `cpu` | Processor | `apps/beonux-hardware` | neutral-mid |
| `chevron-up` | Chevron up | `actions/pan-up` | neutral-mid |
| `clock` | Clock | `apps/clock` | amber |
| `lock` | Lock | `status/lock` | green |
| `shield` | Shield | `actions/shield` | green |
| `repeat` | Repeat | `actions/media-playlist-repeat` | teal |
| `chart-bar` | Bar chart | `actions/chart-bar` | lime |
| `info` | Information | `status/dialog-information` | blue |
| `download` | Download | `actions/document-save` | teal |

Batch 3, the meanings the site redesigns reported missing, in their
priority order: 15 new drawings and 9 the catalogue already drew.

| Name | Title | Line drawing | Hue |
| :--- | :--- | :--- | :--- |
| `zap` | Instant | `actions/zap` | amber |
| `currency-exchange` | Currency exchange | `actions/currency-exchange` | green |
| `webhook` | Webhook | `actions/webhook` | violet |
| `flask` | Lab | `categories/applications-science` | lime |
| `briefcase` | Work | `actions/briefcase` | coral |
| `medical-cross` | Medical | `actions/medical-cross` | green |
| `factory` | Factory | `actions/factory` | neutral-mid |
| `shopping-bag` | Shopping bag | `apps/system-software-install` | coral |
| `handshake` | Partnership | `actions/handshake` | teal |
| `chart-pie` | Pie chart | `actions/chart-pie` | lime |
| `leaf` | Leaf | `actions/leaf` | lime |
| `trophy` | Trophy | `status/trophy-gold` | amber |
| `users` | Team | `apps/system-users` | coral |
| `whistle` | Whistle | `actions/whistle` | teal |
| `first-aid` | First aid | `apps/beonux-recovery` | green |
| `stopwatch` | Stopwatch | `apps/hamster` | amber |
| `bicycle` | Bicycle | `actions/bicycle` | teal |
| `runner` | Running | `actions/runner` | teal |
| `boxing-glove` | Boxing | `actions/boxing-glove` | coral |
| `dice` | Dice | `actions/dice` | coral |
| `wifi` | Wi-Fi | `status/network-wireless` | teal |
| `server` | Server | `places/network-server` | neutral-mid |
| `folder-tree` | Folder tree | `actions/folder-tree` | blue |
| `book` | Book | `apps/gnome-books` | lime |

Batch 4, the meanings the static-site themes asked for (audio,
accounting, open source and academic): 5 new drawings (`vinyl`,
`ticket`, `receipt`, `currency-gbp` and `pencil`) and 4 the catalogue
already drew. Desktop and shield were already meanings, so they are
aliases, not drawings: `monitor` answers `desktop`, `computer` and
`desktop-computer`, and `shield` is batch 2's drawing unchanged
(`shield-check` already answers `security`). `currency-gbp` draws
the sterling sign, a currency sign and not a letter, at the owner's
request ([DESIGN-DELTA.md](DESIGN-DELTA.md)).

| Name | Title | Line drawing | Hue |
| :--- | :--- | :--- | :--- |
| `play` | Play | `actions/media-playback-start` | purple |
| `pause` | Pause | `actions/media-playback-pause` | purple |
| `vinyl` | Vinyl record | `actions/vinyl` | purple |
| `ticket` | Ticket | `actions/ticket` | coral |
| `calculator` | Calculator | `apps/accessories-calculator` | lime |
| `receipt` | Receipt | `actions/receipt` | green |
| `currency-gbp` | Pound sterling | `actions/currency-gbp` | green |
| `package` | Package | `apps/system-software-package-manager` | amber |
| `pencil` | Edit | `actions/pencil` | violet |

Batch 5, the meanings the academic site theme asked for (papers,
licences, performance, quotations and talks): 4 new drawings (`file`,
`scale`, `quote` and `gauge`) and 1 the catalogue already drew
(`microphone`). `gauge` is the power-mode dial lowered 1.5 units so it
sits centred in its square; the OS indicator keeps its place beside the
other power profiles. `microphone` is held when fitted, so its 24 px
file stays symmetric about x = 12 (`fit._held`). Book was already
a meaning, so it is aliases, not a drawing: batch 3's `book` also
answers `books`, `library` and `read`. `file` is the text file's page
without its lines, so the two share an outline and differ in what the
page holds. `quote` draws opening quotation marks as shapes, not as
type ([DESIGN-DELTA.md](DESIGN-DELTA.md)).

| Name | Title | Line drawing | Hue |
| :--- | :--- | :--- | :--- |
| `file` | File | `actions/file` | blue |
| `scale` | Scale | `actions/scale` | blue |
| `gauge` | Gauge | `actions/gauge` | amber |
| `quote` | Quote | `actions/quote` | violet |
| `microphone` | Microphone | `status/microphone` | purple |

## Adding a batch

1. Draw each new line meaning in `glyphs/symbols_family.py` and register
   it in `catalog/symbols.py`, so the desktop gets it too.
2. Draw the solid, duotone and flat siblings in a new
   `family/batchNN.py` and add the batch to `BATCHES`.
3. Add the rows to the table above.
4. `make web`, then `python3 -m tools.family_sheet <out.html>`; look at
   every meaning at every size on both surfaces and fix what is weak.
5. `make check`.
