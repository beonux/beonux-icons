<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0006. World flags in one beonux flag shape

- Status: Proposed (awaiting the owner's confirmation of the shape)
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
- One shape: a 4:3 rounded rectangle on the 24-unit grid (22 by 16.5
  units, radius 1.5) with a 0.5-unit neutral-grey inner hairline at 40%,
  the same in Porcelain and Dusk. Every flag is fitted to 4:3.
- Emblems are reduced to silhouettes that read at 16 px; text is never
  drawn (docs/FLAGS.md lists each simplified flag).
- The flags ship in the `beonux` theme as `scalable/intl/flag-<code>.svg`
  (Context International), and `make flags` exports them for the web to
  `build/web/flags/` with an `index.json`, for the owner to publish to
  cloudcdn.pro.
- docs/FLAGS.md tells a language selector to label each choice with the
  language in its own name and use the flag only as a decorative,
  secondary cue for a region, which keeps the Guidelines' rule in spirit.

## Consequences

- 242 more drawings, all from one generator; a change to a shared shape
  (the Union Flag, a Nordic cross, the rim) changes every flag using it.
- The shape and the selector guidance are recorded in
  docs/DESIGN-DELTA.md for the next edition of the Design System.
- A flag's design changes by law from time to time (Syria in 2025); the
  table is updated then, like any other drawing.
