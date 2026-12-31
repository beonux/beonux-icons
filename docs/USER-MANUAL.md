<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved -->

# Using the icons

In Beonux the icons are already there. They change with light and dark, and folders take the colour that you choose. Open **System Settings > Appearance** for both. You need nothing from this page.

The rest is for another Linux system.

## Install them

```sh
git clone https://github.com/beonux/beonux-icons
cd beonux-icons
make install
```

This copies the themes into `~/.local/share/icons`, for you alone, and nothing is built. For everybody on the computer: `sudo make install PREFIX=/usr/share/icons`.

## Choose them

In GNOME, one line chooses a theme:

```sh
gsettings set org.gnome.desktop.interface icon-theme 'beonux'
```

GNOME Tweaks shows the same list under Appearance. In KDE Plasma it is System Settings > Icons. Other desktops have it in their own settings. An app that is open may show its old icons until you open it again.

| You want | Theme |
| :--- | :--- |
| Icons for a light desktop | `beonux` |
| Icons for a dark desktop | `beonux-dark` |
| Folders in another colour | `beonux-` and one of `indigo`, `green`, `rose`, `coral`, `gilt`, `slate`, `graphite` |
| No colour | `beonux-mono` |
| Everything in one tint | `beonux-tinted` |

Each one has a dark twin, with `-dark` at the end, such as `beonux-rose-dark`. The desktop does not change between the two by itself outside Beonux.

## When you come from another set

| You used | What changes |
| :--- | :--- |
| Papirus | An app that we have no icon for keeps the one from Papirus, if Papirus is installed. Leave it there |
| Adwaita, the set of GNOME | It fills the gaps after Papirus. Leave it there as well |
| Breeze, the set of KDE | It fills no gaps. Install Papirus beside ours, or some small icons are missing in KDE's own programs |
| A set with PNG files | Ours are drawings (SVG) and sharp at every size. A program that cannot show SVG shows no icon |

The theme you had is still there. Note its name first, so that you can go back:

```sh
gsettings get org.gnome.desktop.interface icon-theme
```

## When something goes wrong

| You see | Do this |
| :--- | :--- |
| The old icons are still there | Close the app and open it again. If it is the whole desktop, sign out and in |
| Your theme is not in the list | Look for the folder `~/.local/share/icons/beonux`. If it is not there, run `make install` again |
| An app has the icon of another set | We have none for it yet. [Tell us its name](https://github.com/beonux/beonux-icons/issues) |
| A square or an empty place | The program cannot show SVG files, or no other set fills the gap. Install Papirus |

## Take them away

Choose another theme first. Then, in the same folder:

```sh
make uninstall
```

It takes out each file that it put there, by its name. Use the same `PREFIX` as before if you named one. A theme or a picture of somebody else in that folder stays.

## What you may do with them

You may install the themes and pass them on unchanged. They must be part of Beonux, or of software that runs on Beonux. Changed copies need our word first. The [licence](../LICENSE) has the exact terms.
