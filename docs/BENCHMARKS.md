<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Benchmarks

One full build of every theme (`uv run --frozen python -m beonux_icons.build`),
timed three times from a cold output directory on 2026-12-18:

| Run | Wall time |
| :--- | ---: |
| 1 | 19.49 s |
| 2 | 19.63 s |
| 3 | 19.51 s |

Median **19.5 s**. Output on that day: 10,598 files (10,578 SVG icons and 20
`index.theme`) and 22,706 symlinks, 18 MB; the release archive was 2.0 MB.

Environment: AMD Ryzen AI 9 HX 370 (24 threads), CachyOS Linux, Python
3.13.16, picosvg 0.23.0. The build runs on one core.

`make bench` builds once and fails when the build takes over 120 s or the archive over 3 MB. CI runs it.
