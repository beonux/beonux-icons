<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Comparison with the reference theme

beonux-icons is measured against the icon *names* of the reference theme
in `data/reference-inventory.json` (names only: no artwork was used). The
numbers come from [COVERAGE.md](COVERAGE.md), which `make coverage-check`
keeps current.

| Reference context | Names | Answered by beonux-icons |
| :--- | ---: | ---: |
| actions | 44 | 44 |
| animations | 47 | 47 |
| categories | 61 | 61 |
| devices | 71 | 71 |
| legacy | 272 | 272 |
| mimetypes | 201 | 201 |
| places | 58 | 58 |
| status | 140 | 140 |
| apps | 2,257 | 671 |

The reference numbers leave out the desktop and game names beonux omits on
purpose (`data/out-of-scope.json`). The 1,586 app names not answered are
brands: beonux never redraws a third-party mark, so those apps keep their
own icon on a plate ([THIRD-PARTY-ICONS.md](THIRD-PARTY-ICONS.md)).

Beyond the reference, beonux-icons answers the names beonux itself needs
(privacy indicators, niri actions, modern file types and devices,
`data/required-beonux.json`), 4,358 names in all in `Beonux`.
