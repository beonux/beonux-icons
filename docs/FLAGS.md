<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Flags

beonux-icons draws the flag of every ISO 3166-1 country and territory,
plus the eight flags a language selector needs that are not countries,
in one beonux flag shape. They exist for one job: a secondary cue next
to a language's name in a language or region selector. This note says
what is drawn, how, and how to use the flags without misleading anyone.
The decision is [ADR 0006](adr/0006-world-flags.md).

## What ships

| Set | Count | Where |
| :--- | ---: | :--- |
| ISO 3166-1 alpha-2 codes | 249 | every code, `flag-<code>` |
| Drawings | 242 | 234 countries and territories, 8 others |
| Aliases | 16 | 15 territories that fly their sovereign's flag, and `flag-uk` |
| Not countries | 8 | `eu`, `un`, `gb-eng`, `gb-sct`, `gb-wls`, `es-ct`, `es-pv`, `es-ga` |

- **In the icon themes**: `themes/beonux/scalable/intl/flag-<code>.svg`,
  Context `International`, as the Icon Naming Specification files flags.
  Every other theme inherits them from `beonux`. Flags have no
  `-symbolic` twin (a flag's colours are its meaning) and no hand-tuned
  pixel sizes, so the scalable drawing serves 16 px and up
  (`MinSize=8`).
- **For the web**: `make web` (with the rest of the web subset; `make
  flags` alone) writes `build/web/flags/<code>.svg`, one
  file for each of the 257 codes, and `build/web/flags/index.json`
  (`code`, English `name`, `file`, `kind` of `country` or `other`, and
  `same_as` for an alias). The owner publishes it to cloudcdn.pro with
  the rest of the web subset; it is generated and never committed.

Codes are lower case. A subdivision uses its ISO 3166-2 code
(`gb-sct`, `es-ct`); the EU and the UN use their common codes `eu` and
`un`.

### Aliases, not drawings

One drawing per meaning (AGENTS.md rule 7). A territory whose only flag
in law is its sovereign's is an alias of that flag: in the theme a
symlink, on the web a copy under its own name and title with
`same_as` in the index.

| Alias | Shows | Territories |
| :--- | :--- | :--- |
| `fr` | France | `bl`, `gf`, `gp`, `mf`, `mq`, `nc`, `pm`, `re`, `wf`, `yt` |
| `no` | Norway | `bv`, `sj` |
| `us` | United States | `um` |
| `au` | Australia | `hm` |
| `nl` | Netherlands | `bq` |
| `gb` | United Kingdom | `uk` (the reserved spelling) |

French Southern Territories (`tf`), French Polynesia (`pf`), the
Australian territories with their own flags (`cc`, `cx`, `nf`) and the
British Overseas Territories each have their own flag in law and are
drawn. New Caledonia's Kanak flag and Martinique's 2023 collectivity flag
fly beside the tricolour, not instead of it, so both stay aliases of `fr`
until the owner decides otherwise.

### Left out

- **Northern Ireland**: no official flag since 1972.
- **Kosovo** (`xk`): not an ISO 3166-1 code; add it if a selector needs it.
- **Galicia's arms**: `es-ga` is the civil flag (white with the blue
  band), without the arms.

## The shape

There is no flag shape in the Design Guidelines 0.0.4 or the Build
Workbook 0.0.2, so this one is recorded in
[DESIGN-DELTA.md](DESIGN-DELTA.md) for the next edition:

- a 4:3 rounded rectangle on the 24-unit grid, 22 by 16.5 units at (1,
  3.75), corner radius 1.5 units, so it sits on the same grid as every
  Symbol and lines up beside text at 16, 20 and 24 px;
- a 0.5-unit inner hairline in neutral grey (`#808080`) at 40%, so a
  white edge (Japan, Finland) reads on a white surface and a black edge
  (Germany, Estonia) on a Dusk surface, without a second drawing per
  theme;
- no shadow, no gloss, no squircle: the squircle means "this opens an
  app", and a flag is not one.

Every flag is fitted to 4:3, whatever its official proportions: stripes
and bands stretch; stars, discs, crescents and emblems keep their shape.
Nepal's double pennant is the one flag that is not a rectangle: it sits
inside the shape on a transparent ground. Switzerland and the Vatican,
square in law, fill the shape with their emblem centred.

## How each flag is drawn

`beonux_icons/flags/` builds each flag in Python from its construction
sheet: stripe ratios, cross and saltire widths, star sizes and positions,
and the published colours (facts, not artwork). Nothing is copied or
traced from another flag set, an emoji font or Wikimedia. The Union Flag
follows its sheet (St Patrick's saltire counterchanged); Nordic crosses
sit at their sheet's offset; the stars of China, the United States, the
EU and the Southern Cross are placed by their specifications.

### Simplified emblems

A coat of arms, seal or badge cannot be read at 16 px, and text is never
drawn. Each is reduced to a faithful silhouette in its main colours:

| Simplification | Flags |
| :--- | :--- |
| Coat of arms as a shield silhouette in its main tinctures | `ad`, `do`, `es`, `hr` (checks kept), `md`, `pt`, `rs`, `si`, `sk`, `sm`, `sx` |
| Ensign badge as a shield in its main colours | `ai`, `bm`, `fj`, `fk`, `gs`, `ky`, `ms`, `pn`, `sh`, `tc`, `vg` |
| Eagle as one displayed-eagle silhouette | `al`, `as`, `ec`, `eg`, `kz`, `md`, `me`, `mx`, `rs`, `vi`, `zm`, `zw` |
| Seal or emblem as a disc, wreath and main charge | `af`, `bz`, `ec`, `gt`, `gu`, `mp`, `ni`, `pf`, `py`, `sv`, `un` |
| Animal or figure as a silhouette | `bt` (dragon), `gb-wls` (dragon), `lk` (lion), `ug` (crane), `ki` (frigatebird), `cx` (bosun bird), `pg` (bird of paradise), `im` (triskelion) |
| Building or object as a silhouette | `gi` (castle and key), `kh` (Angkor Wat), `ls` (mokorotlo), `va` (keys and tiara), `bb` (trident), `ke` (shield and spears), `sz` (shield and spears), `mz` (book, hoe and rifle), `om` (khanjar and swords), `ao` (cog and machete) |
| Map or plant as a simplified outline | `aq`, `cy` (island and branches), `cc` (palm), `io` (palm, crown and waves), `lb` (cedar), `nf` (pine), `ht` (palm), `ca` (maple leaf), `gd` (nutmeg), `hk` (bauhinia), `mo` (lotus and bridge) |
| Ornament reduced to its rhythm | `by` (ornament as lozenges), `kz` (ornament), `tm` (five guls as lozenges), `mn` (soyombo as stacked marks), `ge` (bolnur-katskhuri crosses as plain crosses), `mt` (George Cross without its detail), `ir` (emblem) |
| Sun of May as a plain sun, without its face | `ar`, `uy` |
| Text left out | `br` (motto), `tf` (monogram), `vi` (letters), `ir` (takbir bands) |
| Text as an abstract stroke, never letters | `iq` (takbir; without it Iraq would be Yemen), `sa` (shahada) |
| Civil flag, without the arms | `bo`, `cr`, `es-ga`, `pe`, `ve` |

Afghanistan is drawn as the flag the UN seats (black, red and green with
the emblem as a seal), Syria as the flag adopted in 2025 (green, white and
black with three red stars).

## Using flags in a language selector

A flag is a country, not a language. The Design Guidelines 0.0.4 say
"don't use flags to stand for languages" (Writing inclusively, Culture
and region), and their language list names each language in itself. So:

1. **The label is the language, in its own name**: Deutsch, Français,
   Português (Brasil), 日本語. Never a flag alone, and never a flag as
   the only thing that tells two choices apart.
2. **The flag is a secondary cue**, after or before the label, never
   larger than the text. It is decorative: `alt=""` (or `aria-hidden`),
   because the label already says everything.
3. **Show a flag only when the choice is a region**: a locale with a
   region (`fr-CA`), or a site whose editions are per country. A bare
   language with no region gets no flag.
4. **Never pick a country for a language spoken in many**: no flag for
   `ar`, `es-419`, `zh-Hans`, `en`, `pt` alone, `sw`, `eo`.
5. **The UN or EU flag is not a language**: use `eu` only for an
   EU-wide edition, and `un` only for UN content.

| Locale | Label | Flag |
| :--- | :--- | :--- |
| `en-GB` | English (UK) | `gb` |
| `en-US` | English (US) | `us` |
| `en-AU`, `en-CA`, `en-IE`, `en-IN`, `en-NZ`, `en-ZA` | English (Australia) and so on | `au`, `ca`, `ie`, `in`, `nz`, `za` |
| `en` | English | none |
| `fr-FR` | Français (France) | `fr` |
| `fr-CA` | Français (Canada) | `ca` |
| `fr-BE`, `fr-CH` | Français (Belgique), Français (Suisse) | `be`, `ch` |
| `de-DE`, `de-AT`, `de-CH` | Deutsch (Deutschland), (Österreich), (Schweiz) | `de`, `at`, `ch` |
| `pt-PT` | Português (Portugal) | `pt` |
| `pt-BR` | Português (Brasil) | `br` |
| `es-ES` | Español (España) | `es` |
| `es-MX` | Español (México) | `mx` |
| `es-AR`, `es-US` | Español (Argentina), Español (Estados Unidos) | `ar`, `us` |
| `es-419` | Español (Latinoamérica) | none |
| `it-IT` | Italiano | `it` |
| `nl-NL`, `nl-BE` | Nederlands, Nederlands (België) | `nl`, `be` |
| `zh-CN`, `zh-TW`, `zh-HK` | 中文 (中国), 中文 (台灣), 中文 (香港) | `cn`, `tw`, `hk` |
| `ja-JP`, `ko-KR` | 日本語, 한국어 | `jp`, `kr` |
| `ar` | العربية | none |
| `ar-EG`, `ar-SA` | العربية (مصر), العربية (السعودية) | `eg`, `sa` |
| `ca` | Català | `es-ct` |
| `eu` (Basque) | Euskara | `es-pv` |
| `gl` | Galego | `es-ga` |
| `cy` | Cymraeg | `gb-wls` |
| `gd` | Gàidhlig | `gb-sct` |
| `ga` | Gaeilge | `ie` |

The language code `eu` (Basque) and the flag code `eu` (European Union)
are different things: map a locale to a flag through a table like this
one, never by reusing the language subtag as a flag code.

### Markup

The flag file is a 24-unit square with the flag on the icon grid, so it
sits beside a label like any other icon:

```html
<a href="/fr-ca/" hreflang="fr-CA" lang="fr-CA">
  <img src="https://cloudcdn.pro/beonux-icons/v1/flags/ca.svg" alt="" width="20" height="20">
  Français (Canada)
</a>
```

The path under cloudcdn.pro is the owner's to confirm when the web subset
is published. In a right-to-left interface the flag stays on the label's
start side and is never mirrored: a flag has no direction.

## Changing a flag

Change the drawing in `beonux_icons/flags/table_*.py` (or a shared shape
in `draw.py`, `common.py` or `emblems.py`), run `make build`, and commit
the rebuilt `themes/` with it (AGENTS.md rule 5). `tests/test_flags.py`
holds every code to one drawing or one alias, inert SVG, no text, the
shape and the rim, and no two drawings alike.
