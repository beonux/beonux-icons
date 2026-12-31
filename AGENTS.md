<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# AGENTS.md: beonux-icons

Until the owner says that 0.0.1 is ready and merges its pull request to `origin/main`, keep all release work on `feat/v0.0.1`. It has no date. Do not increment the release version or merge that pull request before then.

beonux-icons generates the Beonux icon themes: every icon is an SVG drawn
from one glyph source and held to the Beonux Design System. Its value is
that the set is original, consistent and checked: one drawing per meaning,
one rule per shape, and tests that pin the Design System's numbers. The
portfolio rules in `~/Code/AGENTS.md` (the standards repository) apply;
these are the repository's own, and win where they are stricter.

## Rules

1. **All rights reserved.** Nothing here is open source ([LICENSE](LICENSE)).
   Never add an open-source licence header, and never copy outside code or
   artwork in.
2. **Never redraw a third-party mark.** Brands get their own icon on a
   plate ([docs/THIRD-PARTY-ICONS.md](docs/THIRD-PARTY-ICONS.md)).
3. **Never redraw the Beonux logo.** `brand/logo/` holds the brand kit's
   files unchanged; replace them from the kit, never edit them.
4. **SVG only.** Every icon the build writes is an SVG. PNG renders are for
   review and are never committed or shipped in a theme; the guideline
   figures are published only to cloudcdn.pro (rule 6). The one committed
   binary is the review PDF in `docs/review/` (`make review`), built from
   the LaTeX sources beside it; the Fold wallpaper on its cover is fetched
   at build time and never committed.
5. **Change the generator, never the output.** `themes/` is generated and
   committed, because the OS pulls icon updates from this repository: run
   `make build` and commit it with the generator change (`make
   themes-check` fails otherwise). `docs/COVERAGE.md` is generated and
   checked; `docs/sheets/` is generated and not committed.
6. **Only the logo, the guideline figures, the review document and the
   web subset go to cloudcdn.pro.** The review PDF and its cover image go
   to `beonux-icons/v1/documents/` and `v1/images/` under their version's
   name ([docs/review/](docs/review/README.md)). The README logo is served from there; so are the
   figures in `docs/guidelines/` (`make guide-images`, named
   `guide-<topic>-<version>.png` and never replaced), and the web subset
   that `make web` exports to `build/web/`: the theme marks in
   `ssg-themes/` (each mark's header logo and favicon;
   [docs/THEME-MARKS.md](docs/THEME-MARKS.md)), the web glyphs in
   `glyphs/` (catalogue Symbols in `currentColor`;
   [docs/WEB-GLYPHS.md](docs/WEB-GLYPHS.md)), the web icon family in
   `icons/` (line, solid, duotone and flat; [docs/STYLES.md](docs/STYLES.md))
   and the world flags in
   `flags/` ([docs/FLAGS.md](docs/FLAGS.md)), SVG only, never a tile.
   The web subset is generated, never committed, and published by the
   owner. The icon themes are served from this repository.
7. **One drawing per meaning.** A second name for an icon is an alias in the
   catalogue, never a second drawing. The one exception, the owner's
   ([ADR 0007](docs/adr/0007-web-family-styles.md)): a web family meaning's
   solid, duotone and flat styles are hand-drawn siblings of its line
   drawing, held to its silhouette and metaphor.
8. **Design System first.** The Beonux Design Guidelines
   ([0.0.4](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-design-guidelines-0.0.4.pdf)) and the
   Build Workbook ([0.0.2](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-build-workbook-0.0.2.pdf))
   define every icon and visual; a newer edition supersedes them. A rule
   here that differs from them is recorded in
   [docs/DESIGN-DELTA.md](docs/DESIGN-DELTA.md) with the owner's
   decision, as the change the next edition should carry.
9. **Complexity ceilings** per function: cyclomatic 10, cognitive 15,
   Halstead difficulty 30, 60 lines (500 per file), checked by
   ruff (the first) and `scripts/check_complexity.py` (the others).
10. **No new dependency** without the owner's approval by name, recorded in
   [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md); `dependency-baseline.json`
   only goes down.

## The one command

```sh
make check
```

Then `make gtk` where PyGObject is installed. Report what ran, what it
showed, and what could not run.

## Leave alone

- `LICENSE`, `TRADEMARK.md` and `KEYS.asc`, unless the task is about them.
- `brand/logo/` (see rule 3) and `data/reference-inventory.json` (names
  only, from the reference theme).
- Merging, tagging and publishing: the owner's alone.
