<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Dependencies

Every third-party package is code shipped without being written here, so
the set is kept to the minimum. `uv.lock` pins the whole tree;
`dependency-baseline.json` records how many packages it holds (39), and
`make lint` fails if that number rises, or falls without the baseline
being lowered to match. `make lint` also compares this page with the files
that ask for something: a name without a line here fails, and so does a line
that nothing uses. The icon themes themselves hold no code of others.

## To build the themes

| Package | Why |
| :--- | :--- |
| `picosvg` | Turns the stroked Symbols into filled outlines, because GTK recolours a symbolic icon by setting its fill. Writing a stroke-to-outline converter here would mean owning curve offsetting (it uses skia-pathops). |

It came with the first build (2026-12-18); no separate approval was recorded.

## To check a change (never shipped)

| Package | Why |
| :--- | :--- |
| `ruff` | Lint and format. |
| `radon` | Cyclomatic complexity and Halstead difficulty for `scripts/check_complexity.py`. |
| `complexipy` | Cognitive complexity for the same check. |
| `pip-audit` | Advisory audit of the locked tree (`make audit`). It needs `filelock` 4.2.1 or later, which `pyproject.toml` constrains. |
| `markdownlint-cli2` | The form of the Markdown, run with `npx` in `make lint`. |
| `reuse` | Every file names its licence (`make licences`). CI installs it with pipx. |
| `chardet` | Lets `reuse` read the encoding of a file. |
| `uv` | Installs the locked packages, in the container for developers. |

The owner approved ruff, radon, complexipy, pip-audit, markdownlint-cli2 and
lychee by name on 2026-12-18. No approval is recorded here for the others.

## Container images

| Image | Why |
| :--- | :--- |
| `ubuntu` | The container for developers (`.devcontainer/Dockerfile`): the official image, pinned by digest. |
| `gcr.io/oss-fuzz-base/base-builder-python` | Builds the fuzz targets and brings the engine, Atheris. Pinned by digest. |

## Actions on GitHub

Each is pinned to a full commit, and Dependabot keeps them current.

| Action | Why |
| :--- | :--- |
| `actions/checkout` | Fetches the source for each job. |
| `actions/setup-node` | Brings Node for markdownlint-cli2. |
| `actions/upload-artifact` | Hands the files of a release to the next job. |
| `actions/download-artifact` | Takes those files in the next job. |
| `actions/attest-build-provenance` | Signs where the archive was built, so that anybody can check it. |
| `actions/dependency-review-action` | Stops a pull request that brings a package with a known fault. |
| `astral-sh/setup-uv` | Installs uv and the Python that a job tests. |
| `github/codeql-action` | Looks for faults in the Python and the workflows. The owner approved it on 2026-12-19. |
| `google/clusterfuzzlite` | Runs the fuzz targets on pull requests. |
| `leanprover/lean-action` | Installs Lean and checks the proofs in `proofs/`. |
| `lycheeverse/lychee-action` | Installs lychee, which follows every link (`make linkcheck`). |
| `ossf/scorecard-action` | Rates the safety of this repository every week. |

The portfolio standard (`AGENTS.md` sections 6.1 and 11.2) approves
ClusterFuzzLite, its base image and Atheris as fuzz-only tools; nothing is
added to `uv.lock`, and the targets use the standard library. `make check`
replays the committed corpus without any of them.

## Programs of the system (never shipped)

`make review` builds the review document ([docs/review/](review/README.md))
with tools from the distribution, called as programs, never imported:
**LuaLaTeX** from TeX Live (with `fontspec`, `tcolorbox`, `tikz`, and
TeX Live's `inter` and `jetbrainsmono-otf` fonts), **rsvg-convert** (already
used by `make guide-images` and `make demo`), **magick** (already used by
`make demo`) and **pdftoppm** from poppler. Neither `make check` nor CI runs
`make review`.

In CI, Ubuntu's **libxml2-dev** and **libxslt1-dev** are installed only in
the pre-release Python job: lxml, which picosvg needs, publishes no wheel for
a Python still in pre-release, so it builds from source against these
headers. The owner approved them on 2026-12-19. They leave once lxml ships
wheels for that Python. The GTK job installs `python3-gi`, `gir1.2-gtk-3.0`
and `xvfb` to run the real GTK 3 check.
