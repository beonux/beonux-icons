# Threat Model: Beonux Icon Themes & Generator (`beonux-icons`)

## Scope and Trust Boundaries

This document defines the STRIDE threat model for `beonux/beonux-icons`.
Primary security risks in scope: Active SVG payloads (scripts/handlers/external refs), non-deterministic archive drift, and dependency bloat.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    EXT["<b>Input not trusted</b><br/>Files and downloads"]:::ingress
    READ["<b>Strict reading</b><br/>Refuses the unknown"]:::security
    CORE["<b>beonux-icons</b><br/>Its files, checked by tests"]:::control
    CI["<b>CI</b><br/>Actions pinned to a commit"]:::control
    OUT["<b>Result</b><br/>Checked files and a report"]:::storage
    EXT --> READ
    READ --> CORE
    CORE --> OUT
    CI -.-> OUT
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Where trust begins - input is read strictly before beonux-icons uses
it, and CI checks the result.

**Legend:** blue is what is not trusted, green is a check, amber is what does
the work, grey is what is kept. A solid line is the way of the data, a dotted
line is a check from outside.

**Terms & units:** CI: continuous integration, the checks GitHub runs. Pinned: fixed to one exact
version by its commit.

## STRIDE Analysis and Control Traceability

| Category | Threat Scenario | Mitigation Control | Verification Evidence |
| :--- | :--- | :--- | :--- |
| **Spoofing** | A commit, a tag or an action that somebody else made | Commits and tags signed with SSH keys, actions pinned to a full commit | `KEYS.asc`, `scripts/release.py preflight`, `tests/test_quality_assurance.py` |
| **Tampering** | A changed archive, or themes that the generator did not draw | Checksums and provenance of each release; the committed themes are compared with a fresh build | `make themes-check`, `make release` |
| **Repudiation** | A release that nobody can trace to its source | A signed tag on `main`, and the provenance that GitHub signs | `docs/VERIFYING.md` |
| **Information Disclosure** | An icon that fetches something from outside, or runs a script | Every SVG is refused unless it is inert | `make inert`, `make web-check` |
| **Denial of Service** | A malformed SVG that stops the check | The parser is fuzzed, and what was found stays in the corpus | `fuzz/fuzz_check_svgs.py`, `tests/test_fuzz_corpus.py` |
| **Elevation of Privilege** | A workflow that may do more than it needs | Each job asks for its own rights; no job publishes a release | `.github/workflows/` |

## Vulnerability Disclosure

Security vulnerabilities MUST be reported privately via GitHub Private
Vulnerability Reporting as documented in [SECURITY.md](../SECURITY.md).
