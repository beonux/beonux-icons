<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# 0002. Generate every icon from one glyph source

- Status: Accepted
- Date: 2026-12-18

## Context

A freedesktop theme needs thousands of files: each icon at several sizes,
as `-symbolic` and `-rtl`, in a light and a dark theme, with accent
presets. Drawn by hand, the copies drift apart, and a Design System rule
(a stroke weight, a contrast floor) has to be applied file by file.

## Decision

Every icon is data in Python (a glyph on the 24-unit grid and a catalogue
entry), and renderers write every file from it. Further names are
aliases, written as symlinks, never second drawings. Tests pin the
Design System's numbers against the renderers.

## Consequences

- A rule changes in one place and every icon follows; the tests fail when
  a change breaks the Design System.
- The built themes are output, not source, but they are committed in
  `themes/`, because the OS pulls icon updates from this repository.
  `make themes-check` fails when they differ from a fresh build, so they
  never drift from the generator; releases also attach them as an archive.
- Drawing a new icon means writing path data, not using a drawing app.
