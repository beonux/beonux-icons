<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Policies

## Minimum toolchain

The generator needs **Python 3.12** or later (`requires-python` in
`pyproject.toml`). CI tests 3.12 and the newest stable Python on Linux and
macOS, and the next Python as a pre-release that does not block a merge.

The floor rises only when a dependency or a language feature the code
needs requires it, in its own pull request, with the reason recorded in
the CHANGELOG. The themes themselves need no Python: any desktop that
reads freedesktop icon themes with SVG support (GTK 3 and 4, Qt) uses
them.

## Versions

Versions start at 0.0.1 and rise by 0.0.1 per release; 0.1.0 follows
0.0.999. See [DEVELOPMENT.md](../DEVELOPMENT.md) for the release model.

## Licence

Copyright, all rights reserved ([LICENSE](../LICENSE)); the beonux name,
logo and icons are trademarks ([TRADEMARK.md](../TRADEMARK.md)).
