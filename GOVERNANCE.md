<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Governance

Sebastien Rousseau owns beonux-icons and decides what it draws. The
repository is public, but its contents are not open source: they are
copyright, all rights reserved ([LICENSE](LICENSE)), and the beonux name,
logo and icons are trademarks ([TRADEMARK.md](TRADEMARK.md)).

- **Decisions** are made in pull requests. A change says what changed and
  why in `CHANGELOG.md`, and a decision that will be questioned later gets
  an ADR in `docs/adr/`.
- **Design** follows the beonux Design System; the icons never redraw a
  third-party mark ([docs/THIRD-PARTY-ICONS.md](docs/THIRD-PARTY-ICONS.md)).
- **Merging** into `main` and tagging a release are the owner's alone.
  Agents prepare branches, pull requests and release scripts, and never
  merge or tag ([AGENTS.md](AGENTS.md)).
- **Conduct** is covered by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Roles and responsibilities

| Role | Who | Responsibilities |
| :--- | :--- | :--- |
| Owner | Sebastien Rousseau ([@sebastienrousseau](https://github.com/sebastienrousseau)) | Decides what is drawn; reviews and merges pull requests; signs and tags releases; answers issues and security reports ([SECURITY.md](SECURITY.md)); grants permission under [TRADEMARK.md](TRADEMARK.md). |
| Contributor | Anyone the owner accepts a change from | Proposes changes by issue or pull request, following [CONTRIBUTING.md](CONTRIBUTING.md). |
| Agent | AI assistants working for the owner | Prepare branches, commits and pull requests under [AGENTS.md](AGENTS.md), attributed with `Assisted-by:`; never merge, tag or publish on their own. |

## Continuity

The project has one owner, so its bus factor is 1: no second person holds
the access needed to merge, release or answer reports. This is a known
gap; an arrangement for it will be recorded here when it exists.
