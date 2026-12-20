<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Right to left

In Arabic, Hebrew, Persian and other right-to-left languages, the interface reads from right to left, and so does anything in it that shows direction. beonux ships a mirrored twin of every icon that points, moves or shows progress, and leaves every other icon as it is.

![Four directional symbols, forward, undo, indent and play, with their mirrored twins; a shield and a clock are not mirrored](https://cloudcdn.pro/beonux-icons/v1/images/guide-right-to-left-0.0.1.png)

## Best practices

**Mirror what shows direction.** Arrows, back and forward, undo and redo, indent, media playback and progress all follow the reading direction.

**Don't mirror objects.** A clock, a camera, a shield and a check mark look the same in every language. Mirroring them makes them look wrong.

**Don't mirror text or brands.** beonux glyphs have neither, and third-party artwork is never redrawn.

## How it works

A directional icon is catalogued once, with `rtl=True`, and the build writes its mirror as `<name>-rtl` and `<name>-symbolic-rtl`. GTK picks the `-rtl` file when the interface is right to left and the plain one otherwise. beonux ships 86 such names.

## Resources

### Related

[Symbols](symbols.md), [Accessibility](accessibility.md).

## Change log

| Date | Changes |
| --- | --- |
| December 19, 2026 | New page. |
