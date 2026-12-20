<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Changelog

All notable changes to beonux-icons are recorded here, in the form of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions start
at 0.0.1 and rise by 0.0.1 ([DEVELOPMENT.md](DEVELOPMENT.md)).

## [Unreleased]

### Added

- Theme marks: a logo for each of the 37 static-site themes, one beonux
  glyph each, 23 of them reused from the catalogue and 14 newly drawn
  (`beonux_icons/marks.py`, [docs/THEME-MARKS.md](docs/THEME-MARKS.md)).
- `make web` exports their web subset to `build/web/ssg-themes/`: a
  header logo (adaptive, light, dark and `currentColor`), and a 16 px
  favicon and a 128 px icon in the mark's hue, plain glyphs with no tile,
  per mark, with `index.json`. `make web-check`,
  part of `make check`, holds it to the inert-SVG rule.
- `python3 -m tools.sheet marks` renders the marks for review.
- Symbols for apps and websites, drawn by beonux: menu, heart, cart,
  payment card, bar and line charts, code, cloud, chat, flag, language,
  branch, commit, merge, pull request, fork, document export and import,
  send to, the checkbox and radio set, process completed, keyboard
  brightness and agent, with the names each answers in the reference
  themes as aliases. The cloud, card and conversation are the saas,
  payments and consulting marks' drawings too.
- The Design System's `send-to`, `checkbox-checked`, `document-export`,
  `keyboard-brightness`, `caps-lock` and `agent` now resolve, as do
  `close`, `rss`, `map-marker`, `dark-mode`, `light-mode` and
  `chevron-*`.
- `make web` also exports 55 web glyphs to `build/web/glyphs/`:
  catalogue Symbols in `currentColor`, no tile, with `index.json`
  ([docs/WEB-GLYPHS.md](docs/WEB-GLYPHS.md)).

### Changed

- AGENTS.md rule 6: the web subset (the theme marks and the web glyphs)
  goes to cloudcdn.pro with the README logo.

## [0.0.1] - 2026-12-18

### Added

- The beonux icon themes, generated from one glyph source: `Beonux`,
  `Beonux-Dark`, seven accent-preset themes with dark twins, and the
  `Mono`, `Mono-Light`, `Tinted` and `Tinted-Light` appearances.
- 723 drawings in the Design System's tiers: Ceramic app tiles, Settings
  badges, plate-less devices, folders, file sheets with a hue band,
  emblems, full-colour status art and Symbols. 1,368 aliases make them
  answer 4,358 names.
- Symbols shipped as filled outlines that GTK recolours, with the
  `success`, `warning` and `error` classes on status parts, and
  mirrored `-rtl` twins for directional icons.
- Hand-tuned 16 and 24 px layouts: larger app glyphs, devices as Symbols,
  a keyline on file sheets.
- The beonux logo as `start-here` and `distributor-logo`, from the
  brand kit 0.0.1, unchanged.
- Conformance tests for the Design System: geometry, contrast, glyph
  rules, tiers, coverage, the logo.
- Review tools: SVG contact sheets, in-context mock-ups, a real GTK 3
  check, and the coverage report.
- The repository standards: one gate (`make check`), complexity and
  dependency baselines, an inert-SVG check, reproducible release
  archives, CI, release and Scorecard workflows, and the governance and
  security documents.

[Unreleased]: https://github.com/sebastienrousseau/beonux-icons/compare/v0.0.1...HEAD
[0.0.1]: https://github.com/sebastienrousseau/beonux-icons/releases/tag/v0.0.1
