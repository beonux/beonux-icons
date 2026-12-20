<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0006. World flags in one round beonux flag

- Status: Accepted (shape decided by the owner on 2026-12-20: circle)
- Date: 2026-12-20

## Context

The owner wants every world flag, so the beonux sites' language
selectors can show one beside a language's name. The Design Guidelines
0.0.4 have no flag shape, and say "don't use flags to stand for
languages". Flags are national symbols defined by law: their geometry
and colours are facts, but every existing SVG flag set is someone's
artwork, and AGENTS.md rule 1 forbids copying it in.

## Decision

- Draw every ISO 3166-1 alpha-2 code (249) and the eight flags a
  language selector needs that are not countries (`eu`, `un`, `gb-eng`,
  `gb-sct`, `gb-wls`, `es-ct`, `es-pv`, `es-ga`) in
  `beonux_icons/flags/`, each built in Python from its construction
  sheet. A territory whose only flag in law is its sovereign's is an
  alias, never a second drawing.
- One shape, the owner's decision of 2026-12-20: a circle of diameter 22
  at the centre of the 24-unit grid, the field clipped to it, with a
  0.5-unit neutral-grey inner rim at 40%, the same in Porcelain and Dusk.
  This replaces the proposed 4:3 rounded rectangle, which the owner
  judged too weak.
- One composition, on the golden ratio (`beonux_icons/flags/golden.py`):
  every principal emblem is sized R/phi^k (k = 1 to 4) and centred on
  the centre or a golden position of each axis; a Nordic cross's upright
  stands on the golden section of the diameter; hoist bands and
  triangles end on golden lines; no band is narrower than R/phi^4. The
  exact rules are in docs/FLAGS.md, and `tests/test_flags.py` holds every
  placed emblem to them.
- Emblems are reduced to silhouettes that read at 16 px; text is never
  drawn (docs/FLAGS.md lists each simplified flag).
- The flags ship in the `beonux` theme as `scalable/intl/flag-<code>.svg`
  (Context International), and `make web` exports them for the web to
  `build/web/flags/` with an `index.json`, for the owner to publish to
  cloudcdn.pro.
- docs/FLAGS.md tells a language selector to label each choice with the
  language in its own name and use the flag only as a decorative,
  secondary cue for a region, which keeps the Guidelines' rule in spirit.

## Consequences

- 242 more drawings, all from one generator; a change to a shared shape
  (the Union Flag, a Nordic cross, the rim, the golden ladder) changes
  every flag using it.
- A circle shows less of a flag's corners than a rectangle: cantons,
  hoist emblems and fly badges move inward onto golden positions, and a
  flag's official proportions give way to the composition (docs/FLAGS.md
  lists the flags that needed it).
- The shape and the selector guidance are recorded in
  docs/DESIGN-DELTA.md for the next edition of the Design System.
- A flag's design changes by law from time to time (Syria in 2025); the
  table is updated then, like any other drawing.
