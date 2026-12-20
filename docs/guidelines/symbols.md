<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Symbols

Symbols are the single-colour icons in menus, toolbars, sidebars and panels. They sit next to text, take the text's colour, and have to stay sharp at 16 px.

![The four keylines of the 24-unit grid, a circle, a square, a portrait and a landscape rectangle, each with a symbol drawn on it](https://cloudcdn.pro/beonux-icons/v1/images/guide-symbol-keylines-0.0.1.png)

## Grid and keylines

Every symbol is drawn on a 24 x 24 grid, inside the live area from 3 to 21. Four keylines give shapes of different proportions the same visual weight:

| Keyline | Size (units) | Use for |
| --- | --- | --- |
| Circle | 20 diameter | Round objects, presence, status |
| Square | 18 x 18 | Windows, boxes, grids |
| Portrait | 16 x 20 | Pages, phones, documents |
| Landscape | 20 x 16 | Batteries, screens, cards |

A symbol should look as heavy as the security shield next to it. Compare it on a contact sheet, not on its own.

## Best practices

**Use round caps and joins.** Every stroke ends round and turns round, so symbols feel the same as the Ceramic glyphs they come from.

**Draw straight parts as straight segments.** The build fits them to the pixel grid. A line that only looks straight can't be fitted.

**Stay under twelve strokes.** If a symbol needs more, simplify it until it reads at 32 px, then add a simplified drawing for 16 px.

**Use the dot only for small marks.** Solid dots up to a radius of 1.4 units and solid halves. Everything else is a stroke. The one exception is the head of a punctuation mark, which may be filled up to a radius of 2.75 units so that quotation marks don't read as the digits 66.

**Draw a sign only when the sign is the meaning.** Currency signs and punctuation marks are symbols, not text: the pound sign for money in pounds, quotation marks for a quote. Letters and digits stay out.

**Don't hard-code a colour.** A symbol is drawn in `currentColor`, so it follows the text colour, the accent and the high-contrast theme.

## Pixel fitting

At 16 and 24 px, a 1.5-unit stroke scaled straight from the grid lands between pixels and blurs across two of them. The build moves every straight stroke of 0.5 units or more onto a pixel centre and every straight dot edge onto a pixel edge, then moves the rest of the drawing with them so nothing shifts by more than half a pixel.

![Four symbols at 16 px, shown as enlarged pixels: blurred when scaled straight from the drawing, crisp after pixel fitting](https://cloudcdn.pro/beonux-icons/v1/images/guide-symbol-pixel-fitting-0.0.1.png)

## Sizes

![Four symbols at 16, 24, 32 and 48 px on Porcelain and on Dusk](https://cloudcdn.pro/beonux-icons/v1/images/guide-symbol-sizes-0.0.1.png)

| Size | Stroke |
| --- | --- |
| Scalable, drawn for 24 px | 1.5 units |
| 16 px | 1.25 px |

Where a symbol has a simplified drawing, both sizes use it: the scalable symbol is drawn for 24 px, the size it is mostly shown at.

## Resources

### Related

[App icons](app-icons.md), [Right to left](right-to-left.md), [Accessibility](accessibility.md), [Glyph brief](../GLYPH-BRIEF.md).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. Symbols are fitted to the pixel grid at 16 and 24 px. |
| December 20, 2026 | Currency signs and punctuation marks may be drawn; a punctuation mark's head may be filled up to a radius of 2.75 units. |
