<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Security Policy

## Reporting a Vulnerability

Report a security problem privately through GitHub:
[report a vulnerability](https://github.com/sebastienrousseau/beonux-icons/security/advisories/new). Please do not open a
public issue for it.

You will get an acknowledgement within 7 days, and an assessment with a
plan or a fix within 30 days. The advisory credits you unless you ask
otherwise.

## Supported versions

Only the latest release is supported; a fix ships as the next `0.0.x`.

## Scope

beonux-icons writes SVG files and an `index.theme` per theme. In scope:

- an SVG that makes a renderer (GTK, Qt, librsvg, a browser) run script,
  load a remote resource or read a local file: the icons carry no script,
  no external reference and no embedded bitmap, and `make check` keeps
  it that way;
- a build that writes outside its `--out` directory, or `make install`
  writing outside `PREFIX`;
- a release archive that does not match its `SHA256SUMS`, or whose
  provenance does not verify ([docs/VERIFYING.md](docs/VERIFYING.md)).

## How the repository is protected

- Commits and release tags are SSH-signed; the keys are in `KEYS.asc`.
- Every GitHub Action is pinned by commit SHA and updated by Dependabot.
- Dependencies are locked in `uv.lock`, held to a baseline that only
  goes down, and audited with pip-audit on every push.
- Release archives are built twice and compared, and carry SHA-256 sums,
  an SBOM and build provenance.
- CodeQL analyses the Python and the workflows on every pull request,
  every push to `main` and weekly; findings are code-scanning alerts.
- Every built SVG is parsed by `scripts/check_svgs.py`, which rejects
  script, event handlers, embedded documents, bitmaps, style sheets,
  animations, processing instructions, document type declarations,
  foreign elements and external references. The theme marks' web subset
  (`--web`) may carry one style sheet, and only the exact
  `prefers-color-scheme` colour rule the build writes. Its fuzz target
  (`fuzz/fuzz_check_svgs.py`) runs under ClusterFuzzLite and Atheris on
  pull requests that touch it, and `make check` replays its corpus.

## OpenSSF Scorecard

Scorecard runs weekly and on every push to `main`. SAST (CodeQL) and
Fuzzing (ClusterFuzzLite) are met in code; SAST's score rises as the
commits from before CodeQL leave its window. The checks no code change
can satisfy, and what does:

- **Branch-Protection:** `main`'s ruleset blocks deletion and force
  pushes, and requires signed commits, a pull request and the
  `validate`, `Analyze (python)` and `Analyze (actions)` checks. The
  higher tiers need approving reviews from someone other than the
  author, so they wait for a second maintainer.
- **Code-Review:** approved reviews on merged pull requests, which needs
  a second maintainer.
- **Maintained:** the repository must be 90 days old (from 2027-03-19)
  and active; it clears with time.
- **CII-Best-Practices:** an OpenSSF Best Practices badge, registered by
  the owner.
