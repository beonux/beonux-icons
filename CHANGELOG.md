<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Changelog

All notable changes to beonux-icons are recorded here, in the form of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions start
at 0.0.1 and rise by 0.0.1 ([DEVELOPMENT.md](DEVELOPMENT.md)).

## [0.0.1] - Unreleased

### Highlights

- **One family**: 859 drawings for apps, settings, files and states, in one style. They answer 5,175 names.
- **One line in Files**: the symbols that Files used to draw itself, with heavier lines, are now ours. A star that is set has the line of the others, and a small star inside.
- **Light and dark**: what looks wrong on a dark screen is drawn again for it. Symbols take the colour of the text.
- **Sharp when small**: the sizes 16, 24 and 32 are tuned by hand, and the straight lines of small symbols sit on whole pixels.

### Changes

- **Themes.** `beonux` and `beonux-dark`, seven accent colours, and a plain and a tinted set, each in light and dark: 20 in all.
  A name that is missing comes from Papirus, Adwaita or hicolor.
- **Apps and settings.** Ceramic tiles for the apps of Beonux, badges for the pages of System Settings, and a plain tile under
  the logos of other apps. Those logos are never redrawn.
- **Symbols.** All that the desktop needs, so it uses no icon font. Arrows turn round where people read from right to left.
- **States.** A battery at 10% and a failed check are red, and what needs attention is amber. A camera in use is green, a
  microphone amber and a recording red.
- **Contrast.** The drawing on a tile has 3 to 1 or more against all of it, and a dark tile has a light edge in the dark look.
- **Flags.** 257 round ones: 249 countries and territories, and eight others ([the list](docs/FLAGS.md)).
- **For websites.** `make web` writes symbols in four styles, the flags, and a mark for each of 30 themes, as plain SVG.
- **Nothing hidden in a file.** A check refuses a script, a link to outside or a bitmap in any icon, and fuzz tests try to get
  past it.
- **Install and remove.** `make install` takes a `DESTDIR`, and `make uninstall` removes each file by its name. The
  [manual](docs/USER-MANUAL.md) shows both.
- **How to draw one.** The [guidelines](docs/guidelines/README.md) explain colour, sizes, names and accessibility, and the
  [review](docs/review/README.md) shows the marks, the symbols for websites and the flags on paper.
- **Proportions.** The drawings follow golden steps on the grid. The sizes of the symbols for the desktop are measured, and
  `proofs/` proves that they do.
- **How it is made.** Every theme comes from one source in Python, and two builds give the same bytes. The tests run every line.
  A release has checksums and a list of each part from others.
- **Security.** Whoever reports a fault gets an answer within 14 days.

[0.0.1]: https://github.com/beonux/beonux-icons/releases/tag/v0.0.1
