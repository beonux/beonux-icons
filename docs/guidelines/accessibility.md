<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Accessibility

An icon works for everyone only if it can be seen, told apart and understood without relying on one sense or one setting. beonux checks the parts of that it can measure and draws the rest so they don't depend on colour.

![Six presence states, available, away, idle, busy, invisible and offline, in colour and then all in one ink: the shapes alone still tell them apart](https://cloudcdn.pro/beonux-icons/v1/images/guide-accessibility-0.0.1.png)

## Best practices

**Hold 3:1.** Every Ceramic glyph reaches at least 3:1 against both ends of its tile, and every Settings badge glyph against the top of its badge. Tests fail the build if one doesn't.

**Shape first, colour second.** Each state has its own shape. Available is a check, away is a clock, busy is a bar, invisible is a dashed ring. Remove the colour and you can still tell them apart.

**Let symbols follow the text.** Symbols take the text colour, so they follow the high-contrast theme, the accent and Dark Mode with the text beside them.

**Give every icon a title.** Each SVG carries a `<title>` with the icon's name in words.

**Keep it sharp.** Symbols are fitted to the pixel grid at 16 and 24 px, so a 1.5-unit stroke lands on whole pixels instead of blurring across two.

## Resources

### Related

[Color](color.md), [Status and emblems](status-and-emblems.md), [Symbols](symbols.md), [Right to left](right-to-left.md).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. |
