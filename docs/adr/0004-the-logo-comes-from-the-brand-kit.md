<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0004. The logo comes from the brand kit, unchanged

- Status: Accepted
- Date: 2026-12-18

## Context

`start-here` and `distributor-logo` show the beonux logo. The brand kit
says never to redraw it, and ships drawings tuned for 48 px and up, 24 px
and 16 px, plus a symbolic icon.

## Decision

`brand/logo/` holds unchanged copies of the kit's files (kit 0.0.1).
`beonux_icons/brand.py` only frames them in a square canvas, picks the
kit's drawing for the size, and uses beonux Black in `Beonux` and beonux
White in `Beonux-Dark`. The symbolic icons are the kit's file, byte for
byte. A test checks that every built logo carries the kit's outline.

## Consequences

- A new kit release is applied by copying its files, never by editing.
- The logo sits on no tile, as the kit requires.
