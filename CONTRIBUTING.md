<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Contributing

Thank you for wanting to help. Before you start, note that beonux-icons is
**not open source**: everything in it is copyright Sebastien Rousseau, all
rights reserved ([LICENSE](LICENSE)). Reports of a wrong, missing or
unreadable icon are always welcome as issues. Code or drawing changes are
accepted only when the owner has agreed to them first in an issue.

## Reporting a problem

Open an issue with the icon name, the size, the theme (`beonux`,
`beonux-dark`, ...) and, if you can, a screenshot of where it looks wrong.
Security problems go through [SECURITY.md](SECURITY.md), never an issue.

## Proposing a change

1. Agree the change in an issue first.
2. Read [DEVELOPMENT.md](DEVELOPMENT.md) and [AGENTS.md](AGENTS.md): they
   hold the rules every change is held to (the Design System, no redrawn
   third-party marks, the complexity ceilings).
3. Work on the active `feat/v<next-version>` branch's line, and open the
   pull request with the template.
4. Run `make check` and say in the pull request what it showed.
5. Sign off every commit (`git commit -s`): the `Signed-off-by:` line
   certifies the [Developer Certificate of Origin](https://developercertificate.org/)
   for your change.

The owner will tell you, before a change is merged, on what terms it can be
included; nothing is merged without that agreement.

## Commit messages

Conventional commits: `<type>: <subject>` in at most 50 characters, in the
imperative (`feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`,
`build`, `ci`, `chore`), and a body that says what changed and why,
wrapped at 72 characters.

## Typography

Use the supplied vector wordmark for the Beonux identity. Set editorial headings accompanying icon specimens in Beonux Sans. [Beonux typography standard](https://github.com/beonux/beonux-fonts/blob/feat/v0.0.1/docs/TYPOGRAPHY.md).
