<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0007. The web icon family in four hand-drawn styles

- Status: Accepted (owner decision, 2026-12-20)
- Date: 2026-12-20

## Context

The owner wants cloudcdn.pro to carry the complete beonux web icon
family, at parity with Lucide's meanings (about 2,200), in line, solid,
duotone and flat, as clean SVG. The Design Guidelines 0.0.4 define only
the line style (Icons, "Symbols", p. 37: no fills but small dots and
solid halves). The 2026-12-20 family audit proposed generating solid,
duotone and flat from the line drawing; the owner chose instead to have
each style drawn by hand for every meaning, and to keep round caps and
joins ("sharp" means crisp, pixel-fitted edges).

## Decision

- A meaning keeps one canonical drawing, its catalogue Symbol, which is
  the line style. Its solid, duotone and flat versions are hand-drawn
  siblings on the same grid that must match its silhouette and metaphor
  (`beonux_icons/family/`, [docs/STYLES.md](../STYLES.md)).
- This is an exception to "one drawing per meaning" (AGENTS.md rule 7;
  Design Guidelines, "One drawing, many names", p. 35) granted by the
  owner: the siblings are styles of one drawing, not second drawings of
  a name. Names that mean the same thing stay aliases.
- Duotone uses one colour (`currentColor` with its tone at 0.3), not two
  tokens, so the Design Guidelines' "no second colour in a glyph" holds.
- Flat uses the hue family's two Ceramic stops, walked so each card
  holds one at 3:1, with no outline, plate or gradient.
- The family is exported to `build/web/icons/<style>/` (24 px) and
  `<style>/16/` (16 px), with a sprite per style and `index.json`.
- A meaning enters the family only when all four styles exist; a test
  enforces it, and that each sibling stays on the line silhouette.
- The web glyph export uses the full drawing at 24 px; the hand-tuned
  small drawing ships separately in `glyphs/16/` (owner-reported defect:
  the 24 px files lacked detail).

## Consequences

- About four times the drawing work per meaning: the remaining roughly
  2,150 meanings are scheduled in batches of 24 (docs/STYLES.md).
- A change to a line drawing needs its siblings checked; the silhouette
  test catches the drift it can measure, the review page the rest.
- The solid, duotone and flat recipes are not in the Design System yet
  (docs/DESIGN-DELTA.md).
