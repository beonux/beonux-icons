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

## Build-time system tools (never shipped)

`make review` builds the review document ([docs/review/](review/README.md))
with tools from the distribution, called as programs, never imported:
**LuaLaTeX** from TeX Live (with `fontspec`, `tcolorbox`, `tikz`, and
TeX Live's `inter` and `jetbrainsmono-otf` fonts), **rsvg-convert** (already
used by `make guide-images` and `make demo`), **magick** (already used by
`make demo`) and **pdftoppm** from poppler. No Python package is added; the
generator uses the standard library. Neither `make check` nor CI runs
`make review`.

## CI system packages

Ubuntu's **libxml2-dev** and **libxslt1-dev**, installed only in the
pre-release Python job: lxml, which picosvg needs, publishes no wheel for
a Python still in pre-release, so it builds from source against these
headers. Approved by name by the owner on 2026-12-19. They leave once
lxml ships wheels for that Python. The GTK job installs `python3-gi`,
`gir1.2-gtk-3.0` and `xvfb` to run the real GTK 3 check.

## CI actions

The workflows use the same actions, pinned to the same commit SHAs, as
the standards repository's workflows: `actions/checkout`,
`astral-sh/setup-uv`, `actions/setup-node`, `lycheeverse/lychee-action`,
`actions/dependency-review-action`, `actions/upload-artifact`,
`actions/download-artifact`, `actions/attest-build-provenance`,
`ossf/scorecard-action` and `github/codeql-action/upload-sarif`.
Dependabot keeps them current.

`github/codeql-action/init` and `github/codeql-action/analyze` run the
CodeQL workflow (static analysis of the Python and the workflows). They
come from the same repository, publisher (GitHub) and pinned commit as
`upload-sarif`, so the set of action publishers does not grow. Approved
by name by the owner on 2026-12-19.

## Fuzzing (never shipped)

`google/clusterfuzzlite/actions/build_fuzzers` and `run_fuzzers`, pinned
to a full commit SHA, run the fuzz targets in `fuzz/` on pull requests,
in the OSS-Fuzz Python builder image
(`gcr.io/oss-fuzz-base/base-builder-python`, pinned by digest in
`.clusterfuzzlite/Dockerfile`), which brings the **Atheris** engine.
The portfolio standard (`AGENTS.md` sections 6.1 and 11.2) approves
these for every repository as fuzz-only tools; nothing is added to
`uv.lock`, and the targets use the standard library. `make check`
replays the committed corpus without any of them.
