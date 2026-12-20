<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# App icons

An app icon is the first thing people see of an app, in the launcher, the dock and the window switcher. beonux app icons are Ceramic: a glazed tile in the app's hue, carrying one white or dark glyph that says what the app does.

![A Ceramic app icon enlarged, with callouts for the rim, the sheen, the glyph, the glaze, the superellipse tile and the contact shadow](https://cloudcdn.pro/beonux-icons/v1/images/guide-app-icon-anatomy-0.0.1.png)

## Anatomy

| Layer | Specification |
| --- | --- |
| Tile | Superellipse, n = 5, filling the 128-unit canvas |
| Fill | A vertical gradient between the hue's top and bottom stops |
| Rim | 1.4-unit stroke: light at the top, fading, darker at the bottom; light all round on dark tiles in Dark Mode |
| Sheen | A soft highlight in the upper half |
| Glyph | The 24-unit drawing at 2.6x, 1.65-unit strokes, round caps and joins |
| Glaze | Closed shapes of the glyph filled at 18% of the ink |
| Shadow | A blurred contact shadow under the tile |

## Best practices

**Let the hue name the category and the glyph name the app.** Two terminals share the dark neutral tile; what tells them apart is the glyph. Pick the hue from its meaning (see [Color](color.md)), never to make an icon stand out.

**Keep to one idea.** A calculator is a calculator, not a calculator with a pencil. If the idea needs two objects, find the one that carries it.

**Use the ink the tile gives you.** Light tiles take the dark ink `#2A303C` and the rest take white, so the glyph holds at least 3:1 against the lightest and the darkest part of every tile. Don't change a glyph's ink to match a brand.

**Never put a third-party mark on a tile.** An app with its own brand keeps its artwork on a neutral plate. beonux never redraws another product's logo, a distribution's mark or a website's icon.

**Don't add text.** No letters, numbers, file extensions or wordmarks. They don't read at 16 px and they don't translate. A currency sign or a punctuation mark is a symbol, not text, and may be the glyph when it is the meaning (see [Symbols](symbols.md)).

## Sizes

Each size is drawn from the same glyph. At 32 px and below the glyph is scaled up and its strokes thickened so it keeps its weight, and at 24 px and below a simplified drawing is used where the glyph has one.

![One app icon at 128, 64, 48, 32, 24 and 16 pixels, on Porcelain and on Dusk](https://cloudcdn.pro/beonux-icons/v1/images/guide-app-icon-sizes-0.0.1.png)

| Size | Glyph scale | Stroke (units) |
| --- | --- | --- |
| 128 px (scalable) | 2.6x | 1.65 |
| 32 px | 2.6x | 2.0 |
| 24 px | 3.05x | 2.15 |
| 16 px | 3.35x | 2.4 |

## Desktop considerations

GNOME, KDE Plasma, Cinnamon and the other freedesktop desktops find an app's icon by the name in its `.desktop` file. beonux answers the names in [Coverage](../COVERAGE.md); an app beonux doesn't draw falls through to the theme it inherits.

## Resources

### Related

[Color](color.md), [Dark Mode](dark-mode.md), [Appearances](appearances.md), [Settings badges](settings-badges.md), [Third-party icons](../THIRD-PARTY-ICONS.md).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. Amber and lime tiles take the dark ink; green and teal are a little deeper. |
| December 20, 2026 | A currency sign or a punctuation mark may be the glyph when it is the meaning. |
