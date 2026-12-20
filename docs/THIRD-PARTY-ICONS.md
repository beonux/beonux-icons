# Third-party icons

The rules live in the beonux Design System, Iconography, "Third-party icons"; this note only
maps them onto this repository.

- **This theme draws tier A only**: beonux's own apps, generic categories, Symbols, file
  types, places, devices and emblems.
- **Brand names are not drawn.** `docs/PLATED-APPS.md` lists the reference theme's brand
  and product names (browsers, chat apps, games, distro logos, `web-*` sites). They resolve to
  the app's own icon, plated on the user's machine by `beonux-iconplate` into the
  `beonux-plated` theme, which inherits this one.
- **No `web-*` icons ship.** The plater builds web-app icons from each site's manifest.
- **`BRANDS.md`** (repository root) records each brand's or distro's policy, the decision
  and the date it was checked.
- **A tier B native redraw** needs the project's written permission, recorded in
  `BRANDS.md` before the drawing lands in a catalogue.
