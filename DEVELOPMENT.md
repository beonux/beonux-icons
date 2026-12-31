<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Development

The single entry point for working on beonux-icons: the toolchain, every
gate CI runs and how to run it locally, the test layout and the release
model.

## Toolchain

| Tool | Version | Used for |
| :--- | :--- | :--- |
| Python | 3.12 or later ([docs/POLICIES.md](docs/POLICIES.md)) | the generator, tests and tools |
| [uv](https://docs.astral.sh/uv/) | current | the locked environment (`uv.lock`) |
| Node.js | 24 | `npx markdownlint-cli2` in `make lint` |
| GTK 3 with PyGObject (system Python) | distro | `make gtk` only |
| `rsvg-convert`, `magick` | distro | `make demo`, `make review` and the private PNG review sheets only |
| LuaLaTeX (TeX Live) with `fontspec`, `tcolorbox`, `tikz`, `inter` and `jetbrainsmono-otf`; `pdftoppm` (poppler) | TeX Live 2026 | `make review` only ([docs/review/](docs/review/README.md)) |
| lychee | current | `make linkcheck` only |

`uv` installs everything else from `uv.lock`; each dependency and its
reason are in [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md).

## Every gate

`make check` is the single gate. It runs what CI runs, except the GTK
check and the external link check, which need the system's PyGObject and
the network:

| Target | What it proves |
| :--- | :--- |
| `make lint` | ruff lint and format; complexity ceilings ([AGENTS.md](AGENTS.md)); the dependency baseline; markdownlint; no em dash in Markdown |
| `make test` | the Design System conformance tests (`tests/test_icons.py`) |
| `make line-coverage` | the same tests run every line of the Python in this repository, and of the programs they start (`scripts/coverage.py`); `make check` runs this one |
| `make coverage-check` | `docs/COVERAGE.md` is what the build answers |
| `make inert` | every built SVG is inert: no script, handler, external reference or bitmap |
| `make web-check` | the web subset (theme marks and web glyphs) exports, and every SVG in it is inert |
| `make reproducible` | two builds give a byte-identical release archive |
| `make audit` | pip-audit finds no advisory in the locked tree |
| `make gtk` | real GTK 3 resolves the names and recolours symbolics (plain and status classes) |
| `make linkcheck` | every link in the Markdown resolves |

`make help` lists every target.

## Tests

`tests/test_icons.py` holds every build to the Design System:

- tile and rim geometry and the 48-sample outline; the glyph transform;
- hue spacing and contrast: status colours at 3:1 on both themes' cards,
  white at 3:1 on every emblem and badge, preset accents at 4.5:1;
- glyph rules: at most 12 strokes, on the grid;
- valid SVG from every renderer; symbolics free of hard-coded colour and
  outlined with their status class;
- tiers: tiles only in `apps` and `categories`, no drawing shipped twice;
- theme marks (`tests/test_marks.py`): one per theme, one lower-case
  word each, no name shared with the icon themes, the glyph rules, no two
  alike, reuse by reference, and an inert, valid web subset;
- web glyphs (`tests/test_web_glyphs.py`): each is exactly its catalogue
  icon's Symbol (the full drawing at 24 px, the hand-tuned one at 16),
  `currentColor`, inert and listed in docs/WEB-GLYPHS.md;
  a Symbol and a theme mark with one meaning are one glyph object; the
  Design System's listed names resolve;
- the review document (`tests/test_review.py`): marks inked per
  surface, brand files filled without their style sheet, LaTeX escaping,
  paging, and the flag numbers it quotes;
- the web icon family (`tests/test_family.py`): every meaning in all
  four styles and both sizes, the line style its catalogue Symbol, the
  siblings on its silhouette, no specks, inks by style, no two meanings
  alike, and listed in docs/STYLES.md (its build checks);
- coverage: every name in `data/required-beonux.json`, and every non-brand
  reference name, resolves;
- the programs (`tests/test_build.py`, `test_checks.py`, `test_exports.py`,
  `test_release.py`, `test_sheets.py`, `test_gtk_check.py`): what they
  write, say and return. rsvg-convert, magick, gh, gpg and GTK are small
  stand-ins there (`tests/programs.py`), so nothing else is needed, and
  nothing is fetched or published;
- the logo icons carry the brand kit's outline exactly, in Beonux Black
  and White only.

The generator reads only this repository's own sources and data (see
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)); the one parser of input it
did not write is the inert-SVG check, `scripts/check_svgs.py`, which reads
every built SVG. Its fuzz target, `fuzz/fuzz_check_svgs.py`, runs under
ClusterFuzzLite with Atheris on pull requests that touch it
(`.clusterfuzzlite/`). `make check` replays `fuzz/corpus/check_svgs/`
through the same property without a fuzzer; add every input that once
found a bug there.

## Looking at the icons

```sh
make sheets     # SVG contact sheets, Porcelain and Dusk, in docs/sheets/
make web        # theme marks, web glyphs and the icon family (build/web/icons/) in build/web/
uv run python -m tools.family_sheet /tmp/family.html  # live-SVG review page of the newest family batch
make context    # the icons in a mock bar, dock, Settings sidebar and 16 px file list
make flags      # only the world flags, in build/web/flags/ (make web exports them too)
make review     # the beonux Icons Review PDF in docs/review/, rebuilt from LaTeX (commit it)
make install    # copy themes/ into ~/.local/share/icons
make verify-install  # the same into an empty folder, and compare
make cache      # gtk-update-icon-cache for each theme
```

`make context` reads the Design System's Fold wallpapers from
`WALLPAPER_LIGHT` and `WALLPAPER_DARK`; they are not kept here.

## Release model

Versions start at 0.0.1 and rise by 0.0.1 ([AGENTS.md](AGENTS.md)). Work
for the next version happens on `feat/v<next-version>`, which is the one
pull request into `main`. The owner merges it, then pushes a signed
annotated tag `v<version>` whose message is `beonux-icons v<version>`; the
release workflow checks the tag, builds the archive twice, and writes a
draft `beonux-icons <version> (<band>)` with the archive, `SHA256SUMS`, an SBOM and
build provenance. The owner reads the draft and publishes it. Release highlights are written in `.github/releases/v<version>.md`.

`make release` rehearses all of this without a tag. It makes the archive
and the SBOM twice and compares them, unpacks the archive and compares it
with `themes/`, checks the versions of the last commit, and prints the
notes. It needs no key and sends nothing. Release does the same on GitHub when
it is started by hand without a tag. The provenance is made for a tag only. A tag is refused while `CHANGELOG.md` has entries under Unreleased.
