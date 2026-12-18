<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Dependencies

Every third-party package is code shipped without being written here, so
the set is kept to the minimum. `uv.lock` pins the whole tree;
`dependency-baseline.json` records how many packages it holds (39), and
`make lint` fails if that number rises, or falls without the baseline
being lowered to match.

## Runtime

| Package | Why | Approved |
| :--- | :--- | :--- |
| picosvg 0.23.0 | Turns the stroked Symbols into filled outlines, because GTK recolours a symbolic icon by setting its fill. Writing a stroke-to-outline converter here would mean owning curve offsetting (it uses skia-pathops). | Added with the first build (2026-12-18); no separate approval was recorded |

## Development only (never shipped)

Approved by name by the owner on 2026-12-18, as used in the standards
repository:

| Package | Why |
| :--- | :--- |
| ruff | Lint and format. |
| radon | Cyclomatic complexity and Halstead difficulty for `scripts/check_complexity.py`. |
| complexipy | Cognitive complexity for the same check. |
| pip-audit | Advisory audit of the locked tree (`make audit`). It needs `filelock` 4.2.1 or later, which `pyproject.toml` constrains. |

Outside `uv.lock`, also approved on 2026-12-18: **markdownlint-cli2**
(0.24.2, run with `npx` in `make lint`) and **lychee** (the link check,
`make linkcheck` and CI).

## CI actions

The workflows use the same actions, pinned to the same commit SHAs, as
the standards repository's workflows: `actions/checkout`,
`astral-sh/setup-uv`, `actions/setup-node`, `lycheeverse/lychee-action`,
`actions/dependency-review-action`, `actions/upload-artifact`,
`actions/download-artifact`, `actions/attest-build-provenance`,
`ossf/scorecard-action` and `github/codeql-action/upload-sarif`.
Dependabot keeps them current.
