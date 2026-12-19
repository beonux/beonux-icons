<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Sizes and naming

beonux is a family of freedesktop icon themes. Each theme ships the sizes the desktop asks for, names every icon by the freedesktop and desktop conventions, and inherits what it doesn't draw.

## Sizes

| Folder | Holds | Drawn at |
| --- | --- | --- |
| `scalable/` | Full-colour icons | 128 px |
| `symbolic/` | Symbols | 24 px |
| `32/` | Full-colour icons | 32 px |
| `24/` | Full-colour icons | 24 px |
| `16/` | Full-colour icons and symbols | 16 px |
| `16@2x/` | Links to `32/` | 32 px |
| `24@2x/`, `32@2x/` | Links to `scalable/` | Scalable |

Every file is an SVG. There are no bitmaps in any theme.

## Themes

| Theme | Inherits |
| --- | --- |
| `beonux` | `Papirus`, `Adwaita`, `hicolor` |
| `beonux-dark` | `beonux` |
| `beonux-<preset>` | `beonux` |
| `beonux-<preset>-dark` | `beonux-dark`, `beonux` |
| `beonux-mono-dark`, `beonux-tinted-dark` | `beonux-dark`, `beonux` |
| `beonux-mono`, `beonux-tinted` | `beonux` |

Every chain then ends in `Adwaita` and `hicolor`, so a name beonux doesn't draw still finds an icon. The accents are Indigo, Slate, Rose, Coral, Gilt, Green and Graphite.

## Naming

**One drawing per meaning.** A second name for the same meaning is an alias that points to the first drawing, never a second drawing.

**Use the established name.** Names come from the freedesktop Icon Naming Specification and the names desktops and apps already ask for. beonux answers 723 names directly and 1,365 more as aliases.

**Never differ only in case.** Two names in one context that differ only in upper and lower case can't both be checked out on macOS or Windows. beonux keeps the one apps ask for.

**Let the build add the suffixes.** A catalogue entry is named without `-symbolic` or `-rtl`; the build adds them.

## Resources

### Related

[Coverage](../COVERAGE.md), [Architecture](../ARCHITECTURE.md), [Right to left](right-to-left.md).

### Specifications

[Icon Theme Specification](https://specifications.freedesktop.org/icon-theme-spec/latest/), [Icon Naming Specification](https://specifications.freedesktop.org/icon-naming-spec/latest/).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. |
