<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="beonux-icons logo" width="128" />
</p>

<h1 align="center">beonux-icons</h1>

<p align="center">
  Every icon on the Beonux desktop: glazed Ceramic app tiles, Settings badges, folders, documents and sharp Symbols, all original, generated from one source and checked against the Beonux Design Guidelines.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-icons/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-icons/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-icons"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-icons?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19082"><img src="https://img.shields.io/cii/percentage/19082?style=for-the-badge&label=OpenSSF%20Best%20Practices&logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-All%20rights%20reserved-blue.svg?style=for-the-badge" alt="License: LicenseRef-beonux-All-Rights-Reserved" height="28" /></a>
  <a href="https://github.com/beonux/beonux-icons/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/Python-3.12%2B-93450a.svg?style=for-the-badge&logo=python" alt="Python 3.12 or later" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/demo-0.0.2-2.gif" alt="Someone using beonux in Dusk: the launcher finds Files, Files opens on the niri strip with folders and documents, Terminal and Settings open from the dock, then the control centre switches the desktop to Porcelain and the overview zooms out over every window" width="100%" />
</p>

---

## Contents

<!-- The fragments below hold placeholders until a README fills them in. -->
<!-- markdownlint-disable MD051 -->

**Getting started**

- [Install](#install): the release archive, or `make install` from source
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): install the themes and switch GNOME to them

**The beonux-icons ecosystem**

- [The beonux-icons ecosystem](#the-beonux-icons-ecosystem): the base theme, Dusk, accent presets, Mono and Tinted

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): short matrix; full table at [`docs/COMPARISON.md`](docs/COMPARISON.md)
- [Benchmarks](#benchmarks): headline numbers; full table at [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md)
- [Features](#features): module-level capability list
- [Configuration](#configuration): core options
- [Examples](#examples): runnable example index

**Operational**

- [When not to use beonux-icons](#when-not-to-use-beonux-icons): limitations
- [Development](#development): make targets, fuzzing, CI
- [Security](#security): guarantees and compliance
- [Documentation](#documentation): all reference docs
- [Review document](#review-document): every web mark on Porcelain and Dusk, as a PDF rebuilt from LaTeX
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

<!-- markdownlint-enable MD051 -->

---

## Install

### As a freedesktop icon theme

```sh
mkdir -p ~/.local/share/icons
tar -xzf beonux-icons-0.0.2.tar.gz -C ~/.local/share/icons
```

The themes are also in [`themes/`](themes/) on `main`: a clone, or a pull, gets the latest icons.
The archive will be attached to each [release](https://github.com/beonux/beonux-icons/releases), with
`SHA256SUMS` and build provenance ([docs/VERIFYING.md](docs/VERIFYING.md)). There is no release yet, so
take the themes from a checkout:

```sh
make install                      # copies every theme into ~/.local/share/icons
make install PREFIX=/usr/share/icons
```

---

## Requirements

- **To use the themes:** a desktop that reads freedesktop icon themes with SVG support (GTK 3 and 4,
  Qt). Nothing else.
- **To build them:** Python 3.12 or later and [uv](https://docs.astral.sh/uv/); `uv` installs the
  locked dependencies. CI builds and tests on Linux and macOS with Python 3.12 and 3.15.
- **Optional:** GTK 3 with PyGObject for `make gtk`; `rsvg-convert` and `magick` for `make demo`.

The policy for raising the Python floor is in [docs/POLICIES.md](docs/POLICIES.md).

---

## Quick Start

```sh
make install
gsettings set org.gnome.desktop.interface icon-theme 'beonux'       # Porcelain
gsettings set org.gnome.desktop.interface icon-theme 'beonux-dark'  # Dusk
```

`make install` copies all 20 committed themes from `themes/` into `~/.local/share/icons`. Pick
`beonux` for a light desktop and `beonux-dark` for a dark one; an accent preset such as
`beonux-rose` or `beonux-rose-dark` recolours folders and accent art to match the accent you chose.

---

## The beonux-icons ecosystem

beonux-icons is the icon layer of Beonux. It follows the [Beonux Design Guidelines
0.0.4](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-design-guidelines-0.0.4.pdf) (Icons, Icon theme, the Icon name reference) and the [Build Workbook
0.0.2](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-build-workbook-0.0.2.pdf) (Build the icon themes), and takes the logo unchanged from the Beonux brand kit. Every theme after the first
inherits from `beonux` and draws only what differs.

**Porcelain and Dusk.** Every app icon is a Ceramic tile: a superellipse glazed in its app's hue, lit from above, carrying one white or dark glyph that says what the app does. The same tile holds its edge and its colour on the light Porcelain surface and on the deep blue-black of Dusk.

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-overview-0.0.1.png" alt="Eight Ceramic app icons shown twice, on the light Porcelain surface and on the dark Dusk surface" width="100%" />
</p>

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

**One drawing, six appearances.** Mono and Tinted are not separate artwork. The build puts the same glyph on a neutral glass tile, in the text colour or in your accent, so switching the appearance never changes what an icon means. [Appearances](docs/guidelines/appearances.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-appearances-0.0.1.png" alt="Three app icons in six appearances: Default, Dark, Mono Light, Mono, Tinted Light and Tinted" width="100%" />
</p>

### Find your way around Beonux

Start with the [Beonux website](https://beonux.com/) for a desktop tour, or read the [USB guide](https://github.com/beonux/beonux-iso) to try it on your hardware.

| Area | Repository | What you’ll find |
| --- | --- | --- |
| Discover | [beonux.github.io](https://github.com/beonux/beonux.github.io) | Explore the website and see how the desktop works. |
| Discover | [beonux-wiki](https://github.com/beonux/beonux-wiki) | Read the handbook, from the first boot to troubleshooting. |
| Install | [beonux-iso](https://github.com/beonux/beonux-iso) | Look up the earlier builder of a live USB key. The image of beonux-core replaces it. |
| Install | [beonux-core](https://github.com/beonux/beonux-core) | Inspect the CachyOS image, CPU profiles and verified system files. |
| Install | [beonux-calamares](https://github.com/beonux/beonux-calamares) | Look up the earlier graphical installer. The image of beonux-core brings its own. |
| Desktop | [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | See the Beonux boot splash. |
| Desktop | [beonux-shell](https://github.com/beonux/beonux-shell) | Explore the panel, launcher and controls for the niri desktop. |
| Desktop | [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | Follow the scrolling window manager: a Mac app today, and the start of our own for Beonux. |
| Desktop | [beonux-icons](https://github.com/beonux/beonux-icons) | Browse the icons for the Dusk and Porcelain themes. |
| Desktop | [beonux-fonts](https://github.com/beonux/beonux-fonts) | Get Beonux Sans, its terminal cut and the language fonts. |
| Desktop | [beonux-settings](https://github.com/beonux/beonux-settings) | Find the default shortcuts, terminal settings and session configuration. |
| Desktop | [beonux-ai](https://github.com/beonux/beonux-ai) | Meet the offline assistant, which is off until you turn it on. |
| System | [beonux-decisions](https://github.com/beonux/beonux-decisions) | Read the yes-or-no rules for updates and rollback, and their proofs. |
| Maintenance | [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Check for an update, try it once and choose which system to keep. |
| Maintenance | [beonux-recovery](https://github.com/beonux/beonux-recovery) | Inspect the EFI recovery tools for boot slots and Btrfs snapshots. |
| Project | [beonux-press](https://github.com/beonux/beonux-press) | Find screenshots, artwork and notes for reviewers. |
| Project | [.github](https://github.com/beonux/.github) | Visit the organization profile and find the community guidelines. |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Apps and categories | Ceramic tiles: n = 5 superellipse, glazed glyph, matched to the Design System's masters | Done |
| Settings | Flat hue badges with a white Symbol, deepened until white reaches 3:1 | Done |
| Places, devices, files | Folders, plate-less devices, porcelain file sheets with a hue fold and foot band | Done |
| Emblems | Filled discs with a white rim and glyph | Done |
| Symbols | `-symbolic` in every context, outlined so GTK recolours them, with status classes | Done |
| Small sizes | Hand-tuned 16 and 24 px layouts; `@2x` directories | Done |
| Right to left | Mirrored `-rtl` twins for directional icons | Done |
| Brands | Never redrawn: own icon on a plate ([docs/THIRD-PARTY-ICONS.md](docs/THIRD-PARTY-ICONS.md)) | Policy; plates not built yet |

**Made like an object.** Rim, sheen, glaze and contact shadow are fixed numbers in the generator, taken from the Design System's masters, so every tile catches the light the same way, from the 512 px master down to hand-tuned 32, 24 and 16 px layouts. [App icons](docs/guidelines/app-icons.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-app-icon-anatomy-0.0.1.png" alt="A Ceramic app icon enlarged, with callouts for the rim, the sheen, the glyph, the glaze, the superellipse tile and the contact shadow" width="100%" />
</p>

**Colour you can find things by.** Hue carries identity, the glyph carries meaning. Twelve hue families each stand for a kind of thing, so people learn to find an app by its colour before they read its name, and every glyph holds 3:1 against both ends of its tile. [Color](docs/guidelines/color.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-color-0.0.1.png" alt="Twelve Ceramic tiles, one for each hue family, labelled with the family name and its top and bottom colours" width="100%" />
</p>

**Files you know at a glance.** Folders press their glyph into the front and follow the accent you pick. Documents are porcelain sheets that show their type with a hue and a metaphor, never a file extension. [Folders and documents](docs/guidelines/folders-and-documents.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-folders-and-documents-0.0.1.png" alt="Folders in six accent colours, and five documents: text, spreadsheet, presentation, image and audio" width="100%" />
</p>

**Settings you can scan.** Flat badges in the pane's hue with a white Symbol, deepened until the white reaches 3:1, so a sidebar reads at 28 px without the depth of a full tile. [Settings badges](docs/guidelines/settings-badges.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-settings-badges-0.0.1.png" alt="The Settings sidebar with eight badges, Network, Bluetooth, Display, Sound, Power, Notifications, Appearance and Keyboard, on Porcelain and on Dusk" width="100%" />
</p>

**Symbols that stay sharp.** Every Symbol is drawn on a 24-unit grid with four keylines that give circles, squares and rectangles the same weight. At 16 and 24 px the build moves each straight stroke onto the pixel grid, so it lands crisp instead of blurring across two pixels. [Symbols](docs/guidelines/symbols.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-symbol-keylines-0.0.1.png" alt="The four keylines of the 24-unit grid, a circle, a square, a portrait and a landscape rectangle, each with a symbol drawn on it" width="49%" />
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-symbol-pixel-fitting-0.0.1.png" alt="Four symbols at 16 px, shown as enlarged pixels: blurred when scaled straight from the drawing, crisp after pixel fitting" width="49%" />
</p>

**Status that never relies on colour.** Warnings, errors, presence and emblems each have their own shape as well as their status colour. Print them in one ink and you can still tell away from busy. [Status and emblems](docs/guidelines/status-and-emblems.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-status-and-emblems-0.0.1.png" alt="Five status icons and five emblems, on Porcelain and on Dusk" width="49%" />
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-accessibility-0.0.1.png" alt="Six presence states, available, away, idle, busy, invisible and offline, in colour and then all in one ink: the shapes alone still tell them apart" width="49%" />
</p>

**Ready for every light and every language.** beonux-dark redraws only what changes at night: a light rim for dark tiles, deeper paper and status art. Every icon that points or moves has a mirrored twin for right-to-left languages; a clock or a shield is never mirrored. [Dark Mode](docs/guidelines/dark-mode.md)

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-dark-mode-0.0.1.png" alt="The same five icons, a terminal, Settings, a folder, a document and a Settings badge, on Porcelain and on Dusk" width="49%" />
  <img src="https://cloudcdn.pro/beonux-icons/v1/images/guide-right-to-left-0.0.1.png" alt="Four directional symbols, forward, undo, indent and play, with their mirrored twins; a shield and a clock are not mirrored" width="49%" />
</p>

Every figure is drawn by `make guide-images` from the built themes, and every rule behind it is in [the icon guidelines](docs/guidelines/README.md).

---

## Ecosystem comparison

Measured against the icon names of the reference theme (names only, no artwork):
beonux-icons answers every non-brand name outside `apps`, and 671 of 2,257 app names; the
rest are brands, which Beonux never redraws.

| Project | Non-brand reference names answered | Beonux's own names answered | Third-party marks redrawn |
| :--- | :---: | :---: | :---: |
| **beonux-icons** | 894 of 894 | 130 of 130 | none |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for the evidence and complete matrix.

---

## Benchmarks

The 20 themes hold 12,314 files and 24,326 symlinks, 20 MB; the release archive is 2.6 MB. A full
build took 19.5 s on 18 December 2026, when there were 10,598 files. It has not been timed since.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Full build, every theme | 19.5 s | AMD Ryzen AI 9 HX 370, Python 3.13.16, 18 December 2026 |
| Release archive | 2.6 MB | `make dist` |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for methodology and full results.

---

## Features

- **One source:** 727 drawings, 1,376 aliases, 4,386 names in `beonux`; one drawing per meaning,
  never two copies.
- **Every size:** `scalable` masters, hand-tuned `32`, `24` and `16`, `16@2x`, `24@2x`, `32@2x`
  and `symbolic`.
- **Dark mode:** `beonux-dark` redraws only what changes in Dusk.
- **Accent presets:** folders and accent art follow the user's accent, held to 4.5:1.
- **GTK status colours:** status parts of Symbols carry the `success`, `warning` and `error`
  classes.
- **The Beonux logo:** `start-here` and `distributor-logo` from the brand kit, unchanged.
- **Inert SVG:** no script, event handler, external reference or bitmap in any icon.

---

## Configuration

`make` takes these variables:

| Variable | Default | Meaning |
| :--- | :--- | :--- |
| `OUT` | `themes` | where `make build` writes the themes |
| `PREFIX` | `~/.local/share/icons` | where `make install` copies them |
| `WALLPAPER_LIGHT`, `WALLPAPER_DARK` | `~/Downloads/beonux-fold-*.webp` | the Fold wallpapers (light and dark, as in the Design Guidelines) that `make context` and `make demo` draw on |

The build itself (`python -m beonux_icons.build`) takes `--out DIR` and `--only THEME,...`.

---

## Examples

| Command | Writes |
| :--- | :--- |
| `make sheets` | SVG contact sheets of every drawing, Porcelain and Dusk, in `docs/sheets/` |
| `make context` | the icons in a mock bar, dock, Settings sidebar and 16 px file list, in `docs/sheets/` |
| `make demo` | `.github/demo.gif`, the README demo: someone using Beonux, from the launcher to the overview, Dusk then Porcelain |
| `make gtk` | nothing: loads the theme through GTK 3 and checks lookups and recolouring |

---

## When not to use beonux-icons

- **Outside Beonux, modified:** the icons are copyright, all rights reserved. You may use and
  redistribute them unmodified with Beonux; changing them, or shipping them in another
  product, needs written permission ([LICENSE](LICENSE), [TRADEMARK.md](TRADEMARK.md)).
- **For brand icons:** browsers, chat and other branded apps keep their own icons; beonux-icons
  does not draw them.
- **On desktops without SVG icon support:** there are no PNG fallbacks.
- **For the Cinnamon or Mint desktop's own names and GNOME games:** left out on purpose
  (`data/out-of-scope.json`).

---

## Development

```bash
make build      # regenerate themes/; commit it with the generator change
make check      # the single gate: lint, tests, committed themes fresh, coverage, inert SVGs, reproducible archive, audit
make gtk        # real GTK 3: lookups and symbolic recolouring
make linkcheck  # every link in the Markdown (network)
make help       # every target
```

The generator reads only this repository's own sources. The inert-SVG check that reads every
built icon is fuzzed with ClusterFuzzLite and Atheris on pull requests, and `make check` replays
its corpus. CI runs the gate on Linux and macOS with Python 3.12 and 3.15, plus the GTK
check, the link check and a dependency review. Details in [DEVELOPMENT.md](DEVELOPMENT.md).

---

## Security

- Every built SVG is inert: `make check` scans each one for script, event handlers, external
  references and bitmaps.
- Commits and release tags are SSH-signed ([KEYS.asc](KEYS.asc)); release archives are built twice
  and compared, and carry SHA-256 sums, an SBOM and build provenance.
- Dependencies are locked, held to a baseline that only goes down, and audited on every push;
  every Action is pinned by SHA.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md).

---

## Documentation

- [DEVELOPMENT.md](DEVELOPMENT.md): toolchain, every gate, tests, release model
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): data model and pipeline
- [docs/adr/](docs/adr/index.md): decisions
- [docs/guidelines/](docs/guidelines/README.md): the icon guidelines, with figures
- [docs/GLYPH-BRIEF.md](docs/GLYPH-BRIEF.md): the drawing rules
- [docs/THEME-MARKS.md](docs/THEME-MARKS.md): the static-site theme marks and their web subset
- [docs/WEB-GLYPHS.md](docs/WEB-GLYPHS.md): the web glyphs, catalogue Symbols for websites
- [docs/review/](docs/review/README.md): the Beonux Icons Review, its LaTeX class and how to rebuild it
- [docs/COVERAGE.md](docs/COVERAGE.md) and [docs/COMPARISON.md](docs/COMPARISON.md): which names are answered
- [docs/THIRD-PARTY-ICONS.md](docs/THIRD-PARTY-ICONS.md), [docs/PLATED-APPS.md](docs/PLATED-APPS.md) and [BRANDS.md](BRANDS.md): brands
- [docs/DESIGN-DELTA.md](docs/DESIGN-DELTA.md): what is only here so far, and open decisions
- [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md), [docs/POLICIES.md](docs/POLICIES.md), [docs/VERIFYING.md](docs/VERIFYING.md)

### Review document

The **Beonux Icons Review** sets every mark the web uses on Porcelain and Dusk at the sizes it
ships: the Beonux logo from the brand kit, the 30 theme marks with their inks, the 55 web glyphs,
the icon family in its four styles and the 257 round flags with their golden-ratio rules. It follows the format of the Build
Workbook 0.0.2, and `make review` rebuilds it from LaTeX
([docs/review/](docs/review/README.md)).

<p align="center">
  <a href="https://cloudcdn.pro/beonux-icons/v1/documents/beonux-icons-review-0.0.2.pdf">
    <img src="https://cloudcdn.pro/beonux-icons/v1/images/review-cover-0.0.2.png" alt="The cover of the Beonux Icons Review: the Beonux symbol and the title Icons Review on the Dusk Fold wallpaper" width="100%" />
  </a>
</p>

[Read the review (PDF, 26 pages)](https://cloudcdn.pro/beonux-icons/v1/documents/beonux-icons-review-0.0.2.pdf),
or the copy in this repository:
[`docs/review/beonux-icons-review-0.0.2.pdf`](docs/review/beonux-icons-review-0.0.2.pdf).

---

## Stability guarantees

Versions rise by 0.0.1 per release. The icon names a theme answers, and the theme names, are the
contract: removing or renaming one breaks apps that ask for it, so it is recorded in the
CHANGELOG. Drawings change whenever the Design System does; that is not a break. The minimum
toolchain is Python 3.12, for building only ([docs/POLICIES.md](docs/POLICIES.md)).

---

## License

Copyright © 2026 Sebastien Rousseau. All rights reserved ([LICENSE](LICENSE)). The built themes may
be installed, used and redistributed unmodified with Beonux; nothing may be modified or redrawn
without written permission. The Beonux name, logo and icons are trademarks governed by
[TRADEMARK.md](TRADEMARK.md). Every drawing is original to Beonux; the reference icon set
supplied names only. The logo files in `brand/logo/` come from the Beonux brand kit.
