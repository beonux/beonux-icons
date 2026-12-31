<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Packaging

There is no package of beonux-icons for other distributions, and none is
wanted. The themes are not free to change: [LICENSE](../LICENSE) lets you
install them and pass them on unmodified, as part of Beonux or of
software that runs on Beonux. Debian, Fedora and Arch Linux ask for more
than that, so please do not submit the themes to them.

## In Beonux

The image takes the themes from a full commit of this repository. The
recipe is `packages/beonux-shell/PKGBUILD` in
[beonux-core](https://github.com/beonux/beonux-core), and its line
`_icons=` names the commit.

## On another system, for yourself

```sh
make install                                  # into ~/.local/share/icons
make install PREFIX=/usr/share/icons          # for everybody on the computer
make install DESTDIR=/tmp/stage PREFIX=/usr/share/icons
```

`PREFIX` is the folder of the icon themes, not `/usr/local` as in most
projects, because the themes are all there is to install. `DESTDIR` goes
in front of it, for whoever builds an image. Nothing is built: `themes/`
is committed, and `make themes-check` proves that it is what the source
draws. `make verify-install` installs into an empty folder and compares
every file and link.

`make uninstall`, with the same `PREFIX`, takes these files out again, each
by its name. What somebody else put there stays.

A release will carry one archive with `SHA256SUMS` and build provenance;
[VERIFYING.md](VERIFYING.md) says how to check them.
