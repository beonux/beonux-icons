# Glyph brief

Rules for drawing beonux glyphs. They restate the beonux Design System
(Iconography section) as checkable rules for this generator. Where this
file and the Design System disagree, the Design System wins.

## One source, every tier

A glyph is drawn once, on the 24-unit grid, with `beonux_icons.glyphs.base`:

```python
from .base import g, circ, rect, poly, arc, merge

PRINTER = g(
    fill=(rect(5, 9.5, 14, 7.5, 2),),  # closed shapes: glazed on Ceramic
    line=("M8 9.5V5.5H16V9.5", "M8.5 14.5H15.5"),  # open strokes: never glazed
    dot=(circ(16.3, 12, 0.8),),  # small solid marks only
    small=g(...),  # optional: simplified for 16/24 px
)
```

The same glyph becomes the Ceramic icon (glyph scaled 2.6x on the n = 5
superellipse, white or `#2A303C` ink, 18% glaze), the folder emboss, the
document mark, the Mono tile and the `-symbolic` icon (`currentColor`
strokes, 1.5 at 24 px, 1.25 px at 16 px). Never draw a tier by hand.

## Geometry

- Grid 24 x 24. Keep everything inside 3..21 (the shield spans 5.5..18.5
  x 3.5..20.5); stroke caps reach 0.75 beyond a path.
- Keylines: circle 20 diameter, square 18, portrait 16 x 20, landscape
  20 x 16. Every glyph must look the same visual weight as the shield
  (`core.SECURITY`). Compare on a contact sheet next to it.
- Coordinates on 0.5 steps wherever a stroke runs horizontal or vertical.
  That alone does not make a 1.5 or 1.25 px stroke crisp: the build fits
  every straight stroke of 0.5 units or more onto a pixel centre at 16
  and 24 px, and every straight dot edge onto a pixel edge
  (`beonux_icons/fit.py`, checked by `tests/test_fit.py`). Draw straight
  parts as straight segments so the fitting can find them.
- Corner radii: 2-2.5 for large bodies, 1-1.6 for small parts, 0.8 for
  tiny ones. Round caps and joins always.
- At most 12 strokes (sub-paths in `fill` + `line`). One idea per glyph.
  Dense metaphors are simplified until they read at 32 px; add a
  `small=` drawing when the full one does not read at 16 px.

## Content

- No text, letters, numbers or logos in any glyph. A file type is told
  apart by its metaphor and hue, never by an extension label.
- Currency signs and punctuation marks are symbols, not text, and may be
  drawn when the sign is the meaning: `currency-gbp` draws the pound sign
  and `quote` draws opening quotation marks. Letters and digits stay out.
- `dot` is only for small dots (radius <= 1.4), solid halves, and the
  filled heads of punctuation marks (radius <= 2.75), which keep marks
  such as quotation marks from reading as digits.
- No gradients inside glyphs, no second accent colour.
- Metaphors are beonux's own. Do not trace or imitate another
  platform's icons (Adwaita, Breeze, Papirus, Mint-Y, SF Symbols,
  Material, Fluent). Reference icon sets are used for NAMES only.
- Third-party brands (Firefox, Steam, Discord, any `web-*` site, any
  product logo) are never drawn: the Design System keeps their own
  artwork on a neutral plate (`beonux-iconplate`). Distribution marks
  (Mint, Ubuntu, Fedora, openSUSE) are never drawn either.
- beonux has no logo mark. Never draw a placeholder mark (`start-here`
  uses the Apps grid).

## Hue (Ceramic and documents)

Hue carries identity, the glyph carries meaning. Families
(`palette.HUE`): `neutral-dark`, `neutral-light`, `neutral-mid`, `coral`,
`amber`, `green`, `teal`, `blue`, `violet`, `magenta`, `lime`,
`purple`. Default mapping by meaning:

| Meaning | Hue |
| --- | --- |
| terminals, consoles, system tools | neutral-dark |
| settings, preferences, control panels | neutral-light |
| hardware, devices, drivers | neutral-mid |
| app stores, launchers, games | coral |
| power, energy, time, weather | amber |
| security, privacy, keys, health | green |
| updates, sync, network, transfer | teal |
| files, documents, internet, mail | blue |
| development, code, text editing | violet |
| graphics, photos, design, fonts | magenta |
| science, education, maths | lime |
| media, music, video, audio | purple |

## Catalogue

Each area writes `beonux_icons/catalog/<area>.py` exporting:

```python
ENTRIES: dict[str, dict[str, Icon]]  # context -> icon name -> Icon
ALIASES: dict[str, dict[str, str]]  # context -> alias name -> name in ENTRIES (same context)
```

Contexts: `actions animations apps categories devices emblems emotes
mimetypes places status`. Build entries with `catalog.spec`:
`ceramic(glyph, hue, title)`, `folder(glyph, title, open_=False)`,
`document(glyph, hue, title)`, `symbol(glyph, title)` (only a
`-symbolic` file), `status(glyph, token, title)` (full-colour art in a
status token, plus `-symbolic`). Pass `rtl=True` to also emit a mirrored
`<name>-rtl`. Entry names never end in `-symbolic` or `-rtl`: the build
adds those suffixes. `symbolic=False` turns the `-symbolic` twin off.

## Theme marks

The static-site themes' logos are glyphs too, held to every rule above.
They are listed, with their hues and the web files made from them, in
[THEME-MARKS.md](THEME-MARKS.md).

## Review

Render and look, at full size AND at 16 px, before calling a glyph done:

```sh
python3 -m tools.sheet <area> /tmp/.../sheet.png --size 96 [--only a,b]
```

Each row shows the full icon at 96, 32 and 16 px, then the symbolic on
light at 24 px and on dark at 16 px.
