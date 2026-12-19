<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# HIG audit: the beonux icon themes

An audit of the generated themes against Apple's Human Interface
Guidelines (Icons, App icons, SF Symbols, Right to left), read as a craft
bar and not as a platform to copy. Audited 2026-12-19 on `feat/v0.0.1`,
from commit `511f79a`. Every number below was measured on the built SVGs
rendered by librsvg 2.63.5, the renderer GTK uses, unless it says
otherwise. Labels: **Verified** (measured or reproduced), **Read** (read
in the source), **Inferred** (reasoned, not measured).

## 1. Surface model

| Tier | Role (HIG term) | Files | Shape | Surfaces |
| :--- | :--- | :--- | :--- | :--- |
| Ceramic tile | App icon | SVG, 128/32/24/16 | Pre-masked n = 5 superellipse, shadow and rim drawn in | Dock, launcher, app grid, window switcher |
| Settings badge | Settings icon | SVG | Flat hue squircle | Settings sidebar, menus |
| Device | Interface icon (object) | SVG; a Symbol at 24 px and below | No plate | Device lists, file manager |
| Folder, document | Interface icon (place, file) | SVG | Folder and sheet outlines | File manager, file chooser |
| Emblem | Badge | SVG | Disc with white rim | File corners |
| Status art | Interface icon (state) | SVG, Symbol in a status token | None | Panel, notifications, dialogs |
| Symbol (`-symbolic`) | System symbol | SVG, filled outlines in `currentColor`, GTK status classes | None | Top bar, toolbars, menus, sidebars |

Every icon is a vector drawn from one glyph source; there are no layered
foreground/background stacks and no bitmaps (`scripts/check_svgs.py`).
Appearances: `Beonux` (Porcelain), `Beonux-Dark` (Dusk), seven accent
presets with Dusk twins, and `Mono`, `Mono-Light`, `Tinted`,
`Tinted-Light`. Mirrored `-rtl` and `-symbolic-rtl` twins exist for 86
directional names.

## 2. Context gaps

- The claude.ai conversation named in the request could not be read from
  this session (no tool reads a claude.ai chat). Nothing in this audit
  comes from it.
- The Design System's `tokens.json` is not in this repository, so colour
  proposals below are recorded in [DESIGN-DELTA.md](DESIGN-DELTA.md) and
  still need to reach it.
- Which output scale beonux targets on the Geekom A9 (1x, 2x or
  fractional) is not stated. It decides how much the 16@2x finding
  (4.6) matters.
- The GTK check (`make gtk`) needs PyGObject and did not run on the
  audit machine; GTK's own recolouring of the fitted Symbols is
  therefore verified by CI, not locally.

## 3. Controls checked and not flagged

These look like HIG departures but are right for this platform:

- **Pre-masked tiles with a drawn shadow.** iOS masks a full-bleed square
  and adds depth itself; no Linux compositor does, so the tile has to
  carry its own shape, rim and contact shadow. The shadow fades to under
  1% before the canvas edge, so nothing is cut off.
- **Heavier Symbols at 16 px.** 1.25 px at 16 px against 1.5 px at 24 px
  is weight compensation: ink coverage is 0.19 at 16 px against 0.16 at
  24 px (median of 724 Symbols), the same visual weight at a smaller
  size, as SF Symbols' scales do.
- **Mirrored playback controls.** Apple's Right to left guidance says to
  flip an interface icon that shows forward or backward motion and to
  flip controls that show progress; Adwaita ships the same twins. Clocks,
  check marks and logos are not mirrored here either.
- **Status without colour.** Presence and security states differ by
  shape (check, clock, bar, moon, dashed ring, dot; shield fill), so
  they read without colour.
- **Apple material.** No file in the repository names or draws Apple
  hardware or SF Symbols; `phone-apple-iphone` and the Apple MIME types
  are alias names mapped to generic drawings.

## 4. Findings

### 4.1 Symbols sit between pixels at 16 and 24 px

- **Title / HIG Violation Class:** Broken pixel alignment, soft interface
  icons
- **Severity:** Critical
- **Affected Component:** every `-symbolic` icon and every status art icon
  at 16 px (`16/`) and 24 px (`symbolic/`); worst on `list-remove`,
  `list-add`, `go-next`, `go-previous`, `window-minimize`,
  `window-maximize`, `dialog-warning`, `document-save`, `user-home`
- **Compliance Vector:** Symbols are drawn once on a 24-unit grid. At 16
  px the build scaled that grid by two thirds, so a stroke centred on a
  whole unit lands on a pixel edge (12 units is 8.0 px) and librsvg
  paints it as two 62% grey rows. At 24 px a 1.5 px stroke centred on a
  whole unit gives two 75% rows. Verified: 68% of the 7,710 straight
  strokes missed a pixel centre; `list-remove` had no solid pixel at
  either size. A minus that reads as a grey smear next to crisp text is
  the first thing that marks an icon set as unfinished; the HIG asks
  interface icons to match the weight and sharpness of the text beside
  them.
- **Remediation Guidance:** Fixed. `beonux_icons/fit.py` hints the
  drawing per size: each straight stroke of 0.5 units or more moves onto
  the nearest pixel centre, each straight solid edge onto a pixel edge,
  and every other point moves by the shift of the anchors either side of
  it, interpolated (TrueType's IUP), so curves follow and nothing crosses.
  Points move at most half a pixel; stroke weights stay the Design
  System's. Result: every straight stroke on a pixel centre
  (`tests/test_fit.py`); share of ink in solid pixels, median of 724
  Symbols, 0.48 to 0.65 at 16 px and 0.51 to 0.61 at 24 px; `list-remove`
  0.00 to 0.77 at 16 px. 42 Symbols score lower on that measure; on
  inspection they are dense glyphs whose old drawing was a solid blob
  (`zoom-in`, `zoom-out`), and the fitted drawing reads better.

### 4.2 White ink on light Ceramic hues is below 3:1

- **Title / HIG Violation Class:** Insufficient glyph contrast, app icon
  legibility at small sizes
- **Severity:** High
- **Affected Component:** Ceramic tiles in `amber` (Calendar, Clocks,
  Weather, Power Statistics, Break Timer), `lime` (Calculator,
  Dictionary), `teal` and `green`; all sizes, worst at 16 and 24 px
- **Compliance Vector:** The glyph is white on every coloured tile.
  Verified WCAG contrast of white against the tile top and bottom:
  amber 1.86 and 3.09, lime 2.14 and 4.22, teal 2.48 and 4.74, green
  2.68 and 5.35 (3:1 is the floor for graphics). At 16 px the amber
  glyphs wash into the tile. The renderer already walks Settings badges
  to contrast (`palette.badge`) but Ceramic tiles use the Design
  System's hue map as is.
- **Remediation Guidance:** Fixed, by the owner's decision of
  2026-12-19: amber and lime keep their hues and take the `#2A303C` ink,
  as the silver Settings tile already does (7.13 and 4.28 on amber, 6.18
  and 3.13 on lime); teal becomes `#00A2B1` to `#006D7A` and green
  `#1CA971` to `#007146`, the smallest OKLCH deepening that brings white
  to 3:1 at the top. `tests/test_ceramic_ink.py` holds every Ceramic ink
  at 3:1 against both stops in both themes; it failed on eight tiles
  before the change. The values are recorded in
  [DESIGN-DELTA.md](DESIGN-DELTA.md) for `tokens.json`.

### 4.3 Dark tiles lose their outline on Dusk

- **Title / HIG Violation Class:** Failed Dark-mode silhouette
- **Severity:** High
- **Affected Component:** the Terminal tile (`kitty`, `utilities-terminal`
  and the rest of `neutral-dark`), the Appearance badge
  (`preferences-desktop-theme`), every `Mono` and `Tinted` tile in Dusk
- **Compliance Vector:** A tile is told apart from its surface by its
  drop shadow and a rim that runs light to dark. On the Dusk card
  (`#16172A`) the shadow and the dark lower rim vanish, and the Terminal
  tile's base (`#12151C`) reads 1.04:1 against it (Mono tiles 1.30:1).
  Verified on renders at 128, 48 and 32 px: the lower half of the tile
  dissolves into the dock. The HIG's dark appearance keeps every icon's
  edge defined against dark backgrounds.
- **Remediation Guidance:** Fixed, as a proposed Dusk value. A tile whose
  base reads below 1.5:1 on the Dusk card (`palette.SILHOUETTE`) gets a
  rim that is light all round (white 34%, 14%, 18%; `render.DUSK_RIM`).
  Of four candidates rendered side by side (current, lifted colour,
  light rim, both), the light rim alone kept the tile's dark identity
  and gave a clean edge at every size. `Beonux-Dark` now draws those six
  Terminal-hued tiles and the badge, and the Dusk Mono and Tinted themes
  every tile; `tests/test_dusk.py` holds the rule. The values
  are recorded in [DESIGN-DELTA.md](DESIGN-DELTA.md) for `tokens.json`.

### 4.4 The build differs between Linux and macOS

- **Title / HIG Violation Class:** Non-reproducible geometry (dashes,
  knock-outs and outlines)
- **Severity:** High (it breaks the single gate on one platform or the
  other)
- **Affected Component:** `glyphs/status_geom.dashed`,
  `glyphs/status_geom._simplify` (every knock-out: slashes, badges,
  weather overlaps) and `outline.outline` (symbolic outlines)
- **Compliance Vector:** Verified: a fresh build on macOS differed from
  the committed Linux build in 60 files, so `make themes-check` failed
  on every Mac; once the themes were rebuilt on macOS, CI's x86 Linux
  build failed the same way. Three causes, each a float comparison that
  the last digit of the platform's arithmetic decided: `dashed()` ended
  each dash on the nearest flattened sample (dashes also came out
  uneven, 3.135 to 3.254 units on the invisible ring); the point
  simplifier picked between points equally far from a chord (a
  symmetric arc has pairs) by a plain `>`; and Skia returns a union's
  contours in a platform-dependent order.
- **Remediation Guidance:** Fixed. Each dash starts and ends at its
  exact arc length (`tests/test_dashes.py`); the simplifier treats
  distances within 1e-9 as equal and keeps the first
  (`tests/test_ties.py`); each outline lists its contours in sorted
  order (`tests/test_outline_order.py`). Builds on macOS (arm64) and on
  Linux x86-64 in a container now give the same bytes. Linux arm64
  still differs: see 4.13.

### 4.5 Case-colliding names break checkouts on macOS and Windows

- **Title / HIG Violation Class:** Platform packaging defect
- **Severity:** Medium
- **Affected Component:** `apps/Terminal` and `apps/terminal`,
  `places/Thunar` and `places/thunar`, `apps/org.gnome.GHex` and
  `apps/org.gnome.ghex`, each with `-symbolic`, in every theme and size
  (66 paths)
- **Compliance Vector:** Verified: freedesktop lookups are case-sensitive,
  so both names work on Linux, but a clone on a case-insensitive
  filesystem (macOS by default, Windows) keeps only one of each pair, and
  `make check` there reports the themes as stale. The audit ran on a
  case-sensitive volume to get a faithful build.
- **Remediation Guidance:** Fixed, by the owner's decision of
  2026-12-19: `org.gnome.ghex`, `thunar` and `terminal` are dropped, and
  `org.gnome.GHex`, `Thunar` and `Terminal` kept (`thunar` is listed in
  `data/out-of-scope.json`). `tests/test_names.py` fails if two names in
  a context, entries or aliases, differ only in case; it failed on these
  three pairs before the change.

### 4.6 HiDPI 16 px Symbols are scaled, not drawn

- **Title / HIG Violation Class:** Missing scale variant
- **Severity:** Medium
- **Affected Component:** `16@2x/*` (links to `32/`, which holds no
  Symbols, so GTK falls back to the 24-unit `symbolic/` master)
- **Compliance Vector:** Read: at scale 2 a 16 px Symbol is the 24 px
  master drawn at 32 device pixels, a 2.0 px stroke where 16 px at 2x
  should be 2.5 px (1.25 x 2), with no pixel fitting. SF Symbols ship a
  drawing per scale.
- **Remediation Guidance:** Open, and sized by the output scale beonux
  ships (section 2). Make `16@2x` a real directory of Symbols drawn from
  the 16 px drawing at 32 px with a 2.5 px stroke and fitted by the same
  pass (`fit.FITTED` gains 32 for that directory only).

### 4.7 Dense Symbols still clog at 16 px

- **Title / HIG Violation Class:** Over-detailed glyph at small size
- **Severity:** Medium
- **Affected Component:** `audio-volume-high` and its levels,
  `network-wireless-signal-*` (arcs break into dashes),
  `applications-engineering`, `mail-send`, `zoom-in`, `edit-copy`
- **Compliance Vector:** Verified on magnified 16 px renders: these
  glyphs carry three or more parallel curves or nested shapes inside
  10 px, which no fitting can separate; arcs have no straight stem to
  anchor.
- **Remediation Guidance:** Open: each needs a `small=` drawing, reviewed
  on `tools.sheet` at 16 px: two volume waves instead of three; Wi-Fi
  arcs at radii that land on pixel rows (3, 6, 9 px from the dot) with
  1.25 px strokes; a lens with a plus of arms no longer than 2 px.

### 4.8 The tile outline is not curvature-continuous

- **Title / HIG Violation Class:** Squircle construction (G2 continuity)
- **Severity:** Low
- **Affected Component:** `geometry.squircle()`, every tile, badge and
  Mono tile
- **Compliance Vector:** Verified: the 48 samples are spaced evenly in
  angle, so chords run from 3.5 to 23.9 units (ratio 6.8), and uniform
  Catmull-Rom over such uneven spacing gives a curvature that dips
  negative (-0.023) near the flats and jumps by up to 0.041 at joins,
  where a true n = 5 superellipse is smooth (peak 0.060). The radial
  error is at most 0.062 units, under a tenth of a pixel at 128 px, so
  nobody sees it below 512 px.
- **Remediation Guidance:** Open, for the Design System (the tile is its
  master, byte for byte): sample by arc length, or fit four cubics per
  quadrant to the analytic curve, and re-issue the masters together.

### 4.9 The Design System document borrows Apple's names

- **Title / HIG Violation Class:** Trademark exposure (outside this
  repository)
- **Severity:** Medium
- **Affected Component:** the Design System PDF ("HIG / SF-Regular
  Monochrome"), its mock-up ("AirPods Pro"), and the macOS 27 wallpapers
  stored next to it
- **Compliance Vector:** Read: "SF" is Apple's typeface and symbol family
  and "HIG" Apple's guideline name; product names and Apple wallpapers in
  a design system invite the reading that beonux is derived from Apple
  material. None of it is in this repository (searched).
- **Remediation Guidance:** Rename the weight "Regular" and the document
  "beonux Iconography"; use a generic device name in mock-ups; keep the
  Apple wallpapers out of every beonux repository and release.

### 4.10 The reproducible-archive gate passes without checking on macOS

- **Title / HIG Violation Class:** Silent release gate
- **Severity:** High
- **Affected Component:** `Makefile` (`dist`, and through it
  `reproducible` and `make check`)
- **Compliance Vector:** Verified: BSD tar, the macOS default, has no
  `--sort`, so it exits with an error; the pipe into `gzip` hid the
  error and wrote a 20-byte empty archive with status 0. Two empty
  archives compare equal, so `make reproducible` reported success on
  every Mac without packing a single icon.
- **Remediation Guidance:** Fixed. The recipe runs under `set -o
  pipefail` and uses GNU tar (`gtar` where it is installed). BSD tar now
  fails the target; with GNU tar the archive is 2.2 MB and the gate
  compares real bytes.

### 4.11 Two appearance themes name a parent twice

- **Title / HIG Violation Class:** Theme metadata defect
- **Severity:** Low
- **Affected Component:** `Beonux-Mono-Light` and `Beonux-Tinted-Light`
  (`index.theme`)
- **Compliance Vector:** Verified: both wrote
  `Inherits=Beonux,Beonux,Adwaita,hicolor`. Lookups still resolve, but
  the theme is searched twice on every miss. Introduced with the
  generator in `a3069d7`.
- **Remediation Guidance:** Fixed. The parents are de-duplicated in
  order (`build.variants`); `tests/test_inherits.py` failed on both
  themes before the fix.

### 4.12 The pre-release Python job cannot build lxml

- **Title / HIG Violation Class:** Red CI
- **Severity:** Medium
- **Affected Component:** `.github/workflows/ci.yml`, the Python 3.16
  pre-release job
- **Compliance Vector:** Verified on the CI log: lxml, which picosvg
  needs, publishes no wheel for a pre-release Python, and the source
  build stops for want of the libxml2 and libxslt headers.
- **Remediation Guidance:** Fixed. That job alone installs Ubuntu's
  `libxml2-dev` and `libxslt1-dev`, approved by name by the owner on
  2026-12-19 and recorded in [DEPENDENCIES.md](DEPENDENCIES.md).

### 4.13 Symbolic outlines differ by 0.001 on Linux arm64

- **Title / HIG Violation Class:** Non-reproducible geometry (outline
  rounding)
- **Severity:** Low (CI and macOS agree; a Linux arm64 contributor's
  `make themes-check` fails)
- **Affected Component:** `outline.outline` (Skia via picosvg); 524
  symbolic files
- **Compliance Vector:** Verified in a `linux/arm64` container: Skia's
  stroke outlines land on the other side of a 0.001 rounding step (for
  example 21.188 against 21.187); the arithmetic difference inside
  Skia was not isolated. Present before this fix (593 files at
  `aa598e8`).
- **Remediation Guidance:** Open. Snapping outline coordinates to a
  coarser grid only moves the boundary; the robust fix is to compute
  the outlines in Python instead of Skia, or to declare x86-64 Linux and
  macOS the reference platforms in `CONTRIBUTING.md`. A decision for
  the owner.

## 5. Verification

- `make check` on a case-sensitive volume: lint, format, complexity,
  dependency baseline, Markdown, the test suite, `themes-check`,
  `coverage-check`, inert SVGs, reproducible archive (now with GNU tar),
  advisory audit: all passed.
- New tests were seen to fail first: 5,278 off-centre strokes and
  unequal dashes; dark tiles without a light rim; eight Ceramic inks
  under 3:1; three case-twin pairs; two duplicate parents.
- The guidelines in [guidelines/](guidelines/README.md) draw every
  figure from the generator (`make guide-images`).
- The themes were built on macOS (arm64) and in `linux/amd64` and
  `linux/arm64` containers: macOS and x86-64 Linux give the same bytes;
  arm64 Linux is 4.13.
- Not run here: `make gtk` (no PyGObject on the audit machine); CI runs
  it.
