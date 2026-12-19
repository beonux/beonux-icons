<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Dark Mode

In Dark Mode the surface turns to Dusk, a deep blue-black. Most icons look right on both surfaces, but some need a different treatment to keep their edges, their contrast and their sense of material. The `Beonux-Dark` theme carries those changes and inherits everything else from `Beonux`.

![The same five icons, a terminal, Settings, a folder, a document and a Settings badge, on Porcelain and on Dusk](https://cloudcdn.pro/beonux-icons/v1/images/guide-dark-mode-0.0.1.png)

## What changes in Dark Mode

| Icon | Change |
| --- | --- |
| Dark tiles | A light rim all round, so a near-black tile keeps its edge on Dusk |
| The silver tile | Deeper stops, so Settings doesn't glow |
| Status art and emblems | The Dusk status tokens, lighter and less saturated |
| Paper and folders | Tuned for the darker surface |
| Symbols | No change: they follow the text colour |

## Best practices

**Keep the edge.** A tile whose colour is within 1.5:1 of the Dusk card disappears into it. Those tiles take the light rim; the rest keep the rim they have in the light theme.

**Don't invert.** A Ceramic tile keeps its hue in Dark Mode. Only its rim, and for status art its tokens, change.

**Let symbols follow the text.** A symbol drawn in `currentColor` needs no dark version. Don't ship one.

## Status tokens

| Token | Porcelain | Dusk |
| --- | --- | --- |
| accent | `#4A4EB0` | `#9CA2FF` |
| status-ok | `#1E7442` | `#5AD08F` |
| status-warn | `#935600` | `#F2B451` |
| status-critical | `#B8261C` | `#FF7A6B` |

## Resources

### Related

[Color](color.md), [Appearances](appearances.md), [Status and emblems](status-and-emblems.md).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. Dark tiles and Settings badges get a light rim on Dusk. |
