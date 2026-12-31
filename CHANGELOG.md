<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Changelog

All notable changes to beonux-icons are recorded here, in the form of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions start
at 0.0.1 and rise by 0.0.1 ([DEVELOPMENT.md](DEVELOPMENT.md)).

## [Unreleased]

### Added

- `make uninstall` takes the themes out again, each file by its name, and leaves what is not ours.
- [Using the icons](docs/USER-MANUAL.md): how to install and choose them, and how to go back.
- The list of words that no program used went, with its fuzz target.
- Our own `scripts/check_complexity.py` measures the functions, so radon and complexipy went: 34 locked packages, not 39.
- `make release` rehearses a release: every file twice, compared and unpacked, with its notes.
- [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md) gives a reason for each thing from others, and `make lint` holds it.
- `make install` takes a `DESTDIR`, and `make verify-install` compares what was installed.
- A container for editors, and a page that says why other distributions get no package.
- A report about security gets an answer within 14 days.
- The mark beside the chosen line of a list (`object-select`) is a plain tick. It was a ticked box.
- A tile for the installer of Beonux (`beonux-install`).
- The tests run every line of the Python, held by `make line-coverage` and CI; seven
  unused drawing helpers went, and `release.py` checks a tag's form before Git sees it.
- Follow standards v0.0.27: diagrams carry a caption, a legend and their terms,
  readable in light and dark, and `make check` holds them to it.
- A plain tile for the logos of installed apps (`beonux-plate`), and
  drawings for Beonux AI and QR codes. The settings, notes, system
  monitor, colour picker and QR windows of the shell get their own tiles.
- 62 symbolic drawings for the desktop shell, so it needs no icon font:
  pointer and touch, effects, layout, diagonal arrows, switches, crossed
  out states, weather and moon phases, and more
  ([catalog/shell.py](beonux_icons/catalog/shell.py)).
- A balance check for those drawings. `make balance` measures each one and
  writes the figures as Lean facts, and `proofs/` proves that their named
  parts follow golden-section steps on the grid and that every drawing's
  centre stays within its limit.
- The web icon family ([docs/STYLES.md](docs/STYLES.md),
  [ADR 0007](docs/adr/0007-web-family-styles.md)): each meaning in line,
  solid, duotone and flat, the last three hand-drawn siblings of the line
  drawing. `make web` exports `build/web/icons/<style>/` (24 px) and
  `<style>/16/` (16 px), a sprite per style and `index.json`. Batch 1 is
  the audit's 24 P0 meanings: activity, transfer, audio lines, banknote,
  feather, files, lightbulb, checklist, monitor and phone, verified
  search, store, building, thumbs up and down, wrench and helmet (new
  Symbols, also in the icon themes), and monitor, send, refresh, shield
  check, warning, home, eye and eye off.
- Web family batch 2, the remaining P0 meanings with seven or more uses:
  search, dark and light mode, menu, chevrons up and down, close,
  newspaper, language, bank, code, chat, globe, terminal, text file,
  completed, processor, clock, lock, shield, repeat, bar chart,
  information and download. 17 web glyphs move into the family with
  their drawings, and `glyphs/index.json` names each one's family
  meaning (`family`). Bank, text file and shield are new Symbols, also
  in the icon themes.
- Web family batch 3, the meanings the site redesigns asked for: bolt,
  currency exchange, webhook, flask, briefcase, medical cross, factory,
  shopping bag, handshake, pie chart, leaf, trophy, team, whistle, first
  aid, stopwatch, bicycle, runner, boxing glove, dice, Wi-Fi, server,
  folder tree and book. Fifteen are new Symbols, also in the icon
  themes.
- Web family batch 4, the meanings the site themes asked for: play,
  pause, vinyl record, ticket, calculator, receipt, pound sterling,
  package and pencil. Vinyl, ticket, receipt, pound sterling and pencil
  are new Symbols, also in the icon themes. Monitor also answers
  `computer` and `desktop-computer`; shield is batch 2's.
- Web family batch 5, the meanings the academic site theme asked for:
  file, scale, gauge, quote and microphone. File, scale, quote and
  gauge (the power-mode dial, centred) are new Symbols, also in the icon
  themes; microphone is the microphone Symbol. Book also answers
  `books`, `library` and `read`.
- The microphone Symbol stays symmetric when fitted at 24 px: its axis
  stem no longer skews the capsule and cradle half a pixel to the right
  (status `microphone`, `microphone-in-use`, `gnome-sound-recorder` and
  the three `microphone-sensitivity` levels).
- `python3 -m tools.family_sheet` writes a live-SVG review page of one
  or more batches on Porcelain and Dusk, each meaning's 16 px file also magnified 4x,
  pixel for pixel.
- Theme marks: a logo for each of the 30 static-site themes, one Beonux
  glyph each that says what the theme is for, since each theme's sample
  brand is its own name: 28 newly drawn (a waveform is reused for audio
  and the Security shield for security), each with a hand-tuned 16 px
  drawing where it needs one (`beonux_icons/marks.py`,
  [docs/THEME-MARKS.md](docs/THEME-MARKS.md)). Two hue families exist
  only for the marks: red (security) and antique gold (portfolio).
- `make web` exports their web subset to `build/web/ssg-themes/`: a
  header logo (adaptive, light, dark and `currentColor`), and a 16 px
  favicon and a 128 px icon in the mark's hue, plain glyphs with no tile,
  per mark, with `index.json`. `make web-check`,
  part of `make check`, holds it to the inert-SVG rule.
- `python3 -m tools.sheet marks` renders the marks for review, as
  Symbols with no tile.
- Symbols for apps and websites, drawn by Beonux: menu, heart, cart,
  payment card, bar and line charts, code, cloud, chat, flag, language,
  branch, commit, merge, pull request, fork, document import (the pair
  of v0.0.2's document export), the checkbox and radio set (in
  `checkbox-checked`'s frame), process completed and agent, with the
  names each answers in the reference themes as aliases; v0.0.2's
  export, keyboard brightness and send-to drawings take the reference
  names too. The SaaS mark draws the cloud Symbol's own outline.
- The Design System's `agent` now resolves, as do `close`, `rss`,
  `map-marker`, `dark-mode`, `light-mode` and `chevron-*`.
- `make web` also exports 55 web glyphs to `build/web/glyphs/` (the full
  drawing; the hand-tuned 16 px drawing in `glyphs/16/`):
  catalogue Symbols in `currentColor`, no tile, with `index.json`
  ([docs/WEB-GLYPHS.md](docs/WEB-GLYPHS.md)).
- The world flags: every ISO 3166-1 country and territory (249 codes,
  234 drawings and 15 aliases) and the EU, the UN, England, Scotland,
  Wales, Catalonia, the Basque Country and Galicia, each a circle
  composed on the golden ratio with a hairline rim (the owner's decision
  of 2026-12-20, ADR 0006), as `flag-<code>` in the International
  context of `beonux`. `make web` exports them to `build/web/flags/` with an
  index (`make flags` alone). The golden-ratio rules, usage for language
  selectors and every simplified emblem are in `docs/FLAGS.md`.
- The Beonux Icons Review, `docs/review/beonux-icons-review-0.0.2.pdf`:
  the logo, the 30 theme marks and their inks, the 55 web glyphs, the
  web icon family in its four styles and the 257 round flags on Porcelain
  and Dusk, in the Build Workbook 0.0.2's
  format. `make review` rebuilds it, byte for byte, from the LuaLaTeX
  class `docs/review/beonux-review.cls`, the document
  `docs/review/beonux-icons-review.tex` and the pages `tools/review.py`
  generates from `make web`; the cover's Fold wallpaper is fetched and
  checked against a pinned SHA-256 ([docs/review/](docs/review/README.md)).
- `brand/logo/` also holds the brand kit's avatars, wordmarks and
  favicon, unchanged, for the review's logo page.

### Fixed

- The icons of the print window can be seen after a change between light and dark:
  `document-save` and the small `printer` are one file in both themes, an accent
  line with a light edge ([DESIGN-DELTA.md](docs/DESIGN-DELTA.md)).

### Changed

- `system-run` is a gear. It was a terminal, and Disks shows it on the button for the options of a volume.
- The drawing on an app tile fills one golden step of the tile (66.7 of
  108 units) from 32 pixels up, and `proofs/` proves it.
- The wired network has one drawing, three joined computers. The old plug
  looked like a paint brush.
- Currency signs and punctuation marks may be drawn as glyphs when the
  sign is the meaning, and a punctuation mark's head may be filled up to a
  radius of 2.75 (owner decision 2026-12-20; [docs/GLYPH-BRIEF.md](docs/GLYPH-BRIEF.md),
  [Symbols](docs/guidelines/symbols.md)).
- AGENTS.md rule 6: the web subset (the theme marks and the web glyphs)
  goes to cloudcdn.pro with the README logo and the guideline figures.
- AGENTS.md rules 4 and 6: the review PDF is the one committed binary,
  and it goes to cloudcdn.pro with its cover image.
- `scripts/check_svgs.py --web` (`make web-check`) allows the web
  subset's one style sheet, the exact `prefers-color-scheme` colour rule,
  and nothing else; the icon themes still allow none.
- Users (`system-users`) keeps both people in its 16 and 24 px drawing,
  the app tile's and the Symbol's (it showed one), so the web family's
  `users` reads as a team at every size.

### Removed

- Four Lean files that no drawing or program was held to. The proof of the
  golden proportions stays: it checks the measured figures of the drawings.
- A report about this repository that nobody read, its runbook and its fuzz target. The
  tests still hold that every action is pinned and that no proof is left open.

## [0.0.2] - 2026-12-19

### Changed

- **Breaking:** the themes take the Design Guidelines' names: `beonux`, `beonux-dark`,
  `beonux-mono`, `beonux-tinted`, `beonux-<preset>` and each one's
  `-dark` twin, in lower case. `Beonux-Mono` and `Beonux-Tinted` (Dusk)
  are now `beonux-mono-dark` and `beonux-tinted-dark`. Choose the theme
  again after updating.
- Every theme falls back through Papirus, Adwaita and hicolor.
- The Beonux Design Guidelines 0.0.4 and Build Workbook 0.0.2, served
  from cloudcdn.pro, are the source for every icon rule (`AGENTS.md`,
  `README.md`, `docs/DESIGN-DELTA.md`); the Ceramic ink that differs from
  the guide is recorded there as the owner's decision.

### Added

- Every name in the Design Guidelines' Icon name reference: the Beonux
  apps' IDs (`org.beonux.Files` and nine more), `caps-lock` and
  `send-to` as aliases, and three new Symbols: `document-export`,
  `keyboard-brightness` and `checkbox-checked`. 726 drawings and 1,377
  aliases now answer 4,386 names.
- Fuzzing: `fuzz/fuzz_check_svgs.py` fuzzes the inert-SVG check under
  ClusterFuzzLite and Atheris on pull requests that touch it, and
  `make check` replays its seed corpus (`fuzz/corpus/check_svgs/`).
- The README shows the icons in use: a 20-second demo of someone using
  Beonux, from the launcher through Files, Terminal and Settings on the
  niri strip to the control centre and the overview, in Dusk then
  Porcelain (`make demo` renders it from the built themes with
  `tools/demo.py`), and twelve guideline figures, each with a headline
  and the reason behind it.

### Fixed

- The inert-SVG check (`scripts/check_svgs.py`) parses each file instead
  of searching it, so it now rejects a namespace-prefixed `<s:script>`,
  an entity that expands to markup, an animation that sets `href`, a
  style sheet, an `<?xml-stylesheet?>` instruction and HTML elements,
  which the old patterns let through. No built icon contained any.

## [0.0.1] - 2026-12-19

### Added

- The Beonux icon themes, generated from one glyph source: `Beonux`,
  `Beonux-Dark`, seven accent-preset themes with dark twins, and the
  `Mono`, `Mono-Light`, `Tinted` and `Tinted-Light` appearances.
- 723 drawings in the Design System's tiers: Ceramic app tiles, Settings
  badges, plate-less devices, folders, file sheets with a hue band,
  emblems, full-colour status art and Symbols. 1,365 aliases make them
  answer 4,352 names.
- Symbols shipped as filled outlines that GTK recolours, with the
  `success`, `warning` and `error` classes on status parts, and
  mirrored `-rtl` twins for directional icons.
- Hand-tuned 16 and 24 px layouts: larger app glyphs, devices as Symbols,
  a keyline on file sheets.
- Pixel fitting for Symbols at 16 and 24 px: every straight stroke sits
  on a pixel centre, so a minus, an arrow or a window control renders
  as one dark line instead of two grey ones.
- A light rim in Dusk for tiles too dark to show their edge there: the
  Terminal tile, the Appearance badge and the Mono and Tinted tiles.
- Ceramic glyphs that hold 3:1 against the whole tile: amber and lime
  take the dark `#2A303C` ink, and green and teal are a little deeper.
- The Beonux icon guidelines ([docs/guidelines/](docs/guidelines/README.md)):
  principles, colour, Dark Mode, accessibility, right to left, each icon
  type, sizes and naming, with figures drawn from the build
  (`make guide-images`) and served from cloudcdn.pro.
- An Apple HIG audit of the set ([docs/HIG-AUDIT.md](docs/HIG-AUDIT.md)),
  with what it measured, what it fixed and what needs a decision.
- The Beonux logo as `start-here` and `distributor-logo`, from the
  brand kit 0.0.1, unchanged.
- Conformance tests for the Design System: geometry, contrast, glyph
  rules, tiers, coverage, the logo.
- Review tools: SVG contact sheets, in-context mock-ups, a real GTK 3
  check, and the coverage report.
- The build gives the same bytes on x86-64 Linux and macOS: dashes are
  cut at exact arc lengths (so every dash is the same length), the
  knock-out simplifier breaks ties the same way everywhere, and each
  symbolic outline lists its contours in a fixed order.
- No two names in a context that differ only in case, so every theme
  checks out on macOS and Windows: `org.gnome.ghex`, `thunar` and
  `terminal` give way to `org.gnome.GHex`, `Thunar` and `Terminal`.
- `Inherits=` names each parent once in the Mono Light and Tinted Light
  themes.
- The repository standards: one gate (`make check`), complexity and
  dependency baselines, an inert-SVG check, reproducible release
  archives (packed with GNU tar, and failing if tar fails), CI, release
  and Scorecard workflows, and the governance and security documents.
- CodeQL static analysis of the Python and the workflows, on every pull
  request, every push to `main` and weekly.
- `SECURITY.md` records the Scorecard checks no code change can satisfy,
  and why fuzzing does not apply.

[Unreleased]: https://github.com/beonux/beonux-icons/compare/v0.0.2...HEAD
[0.0.2]: https://github.com/beonux/beonux-icons/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/beonux/beonux-icons/releases/tag/v0.0.1
