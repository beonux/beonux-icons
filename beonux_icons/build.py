"""Write the freedesktop icon themes.

Usage: python3 -m beonux_icons.build [--out themes]

Themes:
  beonux                    Porcelain status art, folder blues (the base)
  beonux-dark               Dusk status art
  beonux-<preset>[-dark]    folders in an accent preset's colours
  beonux-mono[-dark]        Mono appearance (Porcelain / Dusk)
  beonux-tinted[-dark]      Tinted appearance (accent glyphs)

The names and the fallback (Papirus, Adwaita, hicolor) are the Design
Guidelines' (Icon theme); a theme's -dark twin is its Dusk version.

Layout per theme: scalable/<ctx> (masters), 32, 24, 16 (tuned variants),
symbolic/<ctx> (-symbolic, scalable), 16/<ctx> also holds -symbolic tuned
for 16 px, and 16@2x / 24@2x / 32@2x directories link to the next size up.
"""

from __future__ import annotations

import argparse
import shutil
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path

from . import brand, catalog, palette, render
from .catalog.spec import Icon
from .flags import theme as flag_theme
from .outline import outline

FULL_SIZES = (("scalable", 128), ("32", 32), ("24", 24), ("16", 16))
SYMBOLIC_SIZES = (("symbolic", 24), ("16", 16))
HIDPI = {"16@2x": "32", "24@2x": "scalable", "32@2x": "scalable"}
CONTEXT_LABEL = {
    "actions": "Actions",
    "animations": "Animations",
    "apps": "Applications",
    "categories": "Categories",
    "devices": "Devices",
    "emblems": "Emblems",
    "emotes": "Emotes",
    "intl": "International",
    "mimetypes": "MimeTypes",
    "places": "Places",
    "status": "Status",
}
COPYRIGHT = "Copyright (c) 2026 Sebastien Rousseau. All rights reserved."
PRESETS = [p for p in palette.ACCENT_PRESETS if p != "blue"]
# An accent-preset theme redraws its folders and every icon inked in `accent`
# (unread mail, available updates, new and favourite emblems), so they follow
# the accent the user picked. Everything else is inherited.
PRESET_KINDS = ("folder", "status", "emblem")  # blue is the base theme's folder blues


@dataclass(frozen=True)
class Variant:
    """One theme: which icons it draws and how."""

    name: str
    comment: str
    inherits: str
    theme: str = "light"  # status-art tokens
    preset: str | None = None  # folder colours
    mono: str | None = None  # None, "mono" or "tinted"
    kinds: tuple[str, ...] = ("ceramic", "badge", "device", "emblem", "folder", "document", "symbol", "status")


BASE = "beonux"
DARK = "beonux-dark"
FALLBACK = "Papirus,Adwaita,hicolor"


def variants() -> list[Variant]:
    """Every theme this build writes."""
    out = [
        Variant(BASE, "beonux Ceramic icons and Symbols", FALLBACK),
        Variant(
            DARK,
            "beonux, Dusk: status art, emblems, paper, folders, the silver tile and dark-tile rims tuned for dark",
            f"{BASE},{FALLBACK}",
            theme="dark",
            kinds=("status", "symbol", "emblem", "document", "folder", "ceramic", "badge", "device"),
        ),
    ]
    for p in PRESETS:
        label = p.capitalize()
        out.append(
            Variant(
                f"{BASE}-{p}",
                f"beonux, {label} accent: folders and accent-coloured art",
                f"{BASE},{FALLBACK}",
                preset=p,
                kinds=PRESET_KINDS,
            )
        )
        out.append(
            Variant(
                f"{BASE}-{p}-dark",
                f"beonux, {label} accent, Dusk",
                f"{DARK},{BASE},{FALLBACK}",
                theme="dark",
                preset=p,
                kinds=PRESET_KINDS,
            )
        )
    for mode, theme, suffix, base in (
        ("mono", "dark", "-dark", DARK),
        ("mono", "light", "", BASE),
        ("tinted", "dark", "-dark", DARK),
        ("tinted", "light", "", BASE),
    ):
        name = f"{BASE}-{mode}{suffix}"
        out.append(
            Variant(
                name,
                f"beonux, {mode.capitalize()} appearance",
                ",".join(dict.fromkeys((base, BASE, *FALLBACK.split(",")))),
                theme=theme,
                mono=mode,
                kinds=("ceramic",),
            )
        )
    return out


Renderer = Callable[[int, bool], str]


def _full_renderer(icon: Icon, v: Variant) -> Renderer | None:
    """The renderer for an icon in a variant, or None when the variant keeps the parent's."""
    kind, g, t = icon.kind, icon.glyph, icon.title

    def accent(theme: str) -> str:
        return palette.accent_for(v.preset, theme)

    if kind == "ceramic" and v.mono:
        return lambda s, m: render.mono(g, t, v.theme, v.mono == "tinted", s, m)
    if _same_in_dusk(icon, v):
        return None  # identical in both themes: inherit from beonux
    table: dict[str, Renderer] = {
        "edged": lambda s, m: render.edged(icon.symbolic_glyph, s, t, m),
        "ceramic": lambda s, m: render.ceramic(g, icon.hue, t, s, m, v.theme),
        "badge": lambda s, m: render.badge(g, icon.hue, t, s, m, v.theme),
        "device": lambda s, m: _device(icon, v.theme, s, m),
        "emblem": lambda s, m: render.emblem(g, accent("light") if _accent(icon) else icon.hue, t, s, v.theme),
        "folder": lambda s, m: render.folder(render.Emboss(g, icon.native), t, v.preset, s, icon.open_, m, v.theme),
        "document": lambda s, m: render.document(g, icon.hue, t, s, m, v.theme),
        "status": lambda s, m: render.status(g, accent(v.theme) if _accent(icon) else icon.token, v.theme, s, t, m),
        # Symbols also answer their non-symbolic name (GTK 3 toolbars ask for
        # `edit-copy`): the same drawing in text-primary for the theme.
        "symbol": lambda s, m: render.status(g, "text-primary", v.theme, s, t, m),
    }
    return table.get("edged" if icon.edged and kind == "symbol" else kind)


def _device(icon: Icon, theme: str, size: int, mirror: bool) -> str:
    """Hardware; at list sizes an edged one is a single drawing for both themes."""
    if icon.edged and size <= render.TINY:
        return render.edged(icon.symbolic_glyph, size, icon.title, mirror)
    return render.device(icon.glyph, icon.title, size, mirror, theme, icon.symbolic_glyph)


def _same_in_dusk(icon: Icon, v: Variant) -> bool:
    """Whether a Dusk variant would draw a tile exactly as beonux does.

    A Ceramic tile differs when its hue has Dusk values or needs the light
    rim; a Settings badge differs only when it needs the light rim.
    """
    if v.theme != "dark" or icon.kind not in {"ceramic", "badge"}:
        return False
    if icon.kind == "badge":
        return not palette.light_rim(palette.badge(icon.hue)[1], "dark")
    _, bottom, _ = palette.ceramic(icon.hue, "dark")
    return not (palette.HUE.get(icon.hue, icon.hue) in palette.CERAMIC_DARK or palette.light_rim(bottom, "dark"))


def _accent(icon: Icon) -> bool:
    return "accent" in {icon.token, icon.hue}


def _draws(v: Variant, icon: Icon) -> bool:
    """Whether a variant writes its own copy of an icon (else it inherits)."""
    if icon.kind not in v.kinds:
        return False
    return not (v.preset and icon.kind in {"status", "emblem"} and not _accent(icon))


def _symbolic_class(icon: Icon) -> str | None:
    """GTK recolour class for a status icon or a status-coloured emblem."""
    return palette.STATUS_CLASS.get(icon.token or icon.hue or "")


def _symbolics(name: str, icon: Icon, mirror: bool) -> Iterator[tuple[str, str]]:
    tail = "-rtl" if mirror else ""
    for folder, px in SYMBOLIC_SIZES:
        art = render.symbolic(icon.symbolic_glyph, px, icon.title, mirror)
        yield f"{folder}|{name}-symbolic{tail}", outline(art, _symbolic_class(icon))


def _files(name: str, icon: Icon, v: Variant) -> Iterator[tuple[str, str]]:
    """Yield (relative directory, file stem) and SVG text for one icon."""
    mirrors = (False, True) if icon.rtl else (False,)
    full = _full_renderer(icon, v)
    symbolic = v.name == BASE and (icon.kind == "symbol" or icon.symbolic)
    for mirror in mirrors:
        tail = "-rtl" if mirror else ""
        if full is not None:
            yield from ((f"{folder}|{name}{tail}", full(px, mirror)) for folder, px in FULL_SIZES)
        if symbolic:
            yield from _symbolics(name, icon, mirror)


def _write(root: Path, ctx: str, key: str, svg: str) -> None:
    folder, stem = key.split("|")
    path = root / folder / ctx / f"{stem}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


ALIAS_SUFFIXES = ("", "-rtl", "-symbolic", "-symbolic-rtl")


def _link_one(d: Path, alias: str, target: str) -> int:
    """Link every variant of `alias` in directory `d` to its target; return the count."""
    other, _, name = target.rpartition("/")
    home = d.parent / other if other else d
    rel = f"../{other}/" if other else ""
    count = 0
    for suffix in ALIAS_SUFFIXES:
        src, dst = home / f"{name}{suffix}.svg", d / f"{alias}{suffix}.svg"
        if src.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.symlink_to(f"{rel}{src.name}")
            count += 1
    return count


def _link_aliases(root: Path, ctx: str, aliases: dict[str, str]) -> int:
    folders = {f for f, _ in FULL_SIZES} | {f for f, _ in SYMBOLIC_SIZES}
    return sum(
        _link_one(root / folder / ctx, alias, target)
        for folder in folders
        if (root / folder).is_dir()
        for alias, target in aliases.items()
    )


def _link_hidpi(root: Path) -> None:
    for scaled, source in HIDPI.items():
        for ctx_dir in sorted((root / source).glob("*")) if (root / source).is_dir() else []:
            link = root / scaled / ctx_dir.name
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(Path("..") / source / ctx_dir.name, target_is_directory=True)


def _section(folder: str, ctx: str) -> str:
    label = CONTEXT_LABEL[ctx]
    base = folder.split("@", maxsplit=1)[0]
    lines = [f"[{folder}/{ctx}]", f"Context={label}"]
    if base in {"scalable", "symbolic"}:
        size, low = ("128", "33") if base == "scalable" else ("16", "8")
        low = "8" if ctx == flag_theme.CONTEXT else low  # flags have no pixel sizes: scalable serves 16 px up
        lines += [f"Size={size}", f"MinSize={low}", "MaxSize=512", "Type=Scalable"]
    else:
        lines += [f"Size={base}", "Type=Fixed"]
    if "@2x" in folder:
        lines.append("Scale=2")
    return "\n".join(lines)


def _index(root: Path, v: Variant) -> None:
    dirs = sorted(f"{p.parent.name}/{p.name}" for p in root.glob("*/*") if p.is_dir() and p.parent.name != root.name)
    head = [
        f"# {COPYRIGHT}",
        "# Licence: LICENSE; the beonux name, logo and icons: TRADEMARK.md.",
        "[Icon Theme]",
        f"Name={v.name}",
        f"Comment={v.comment}",
        f"Inherits={v.inherits}",
        "Example=folder",
        "DesktopDefault=48",
        "ToolbarDefault=24",
        "MenuDefault=16",
        "PanelDefault=24",
        f"Directories={','.join(dirs)}",
    ]
    body = [_section(*d.split("/")) for d in dirs]
    (root / "index.theme").write_text("\n".join(head) + "\n\n" + "\n\n".join(body) + "\n", encoding="utf-8")


def _write_drawings(root: Path, reg: catalog.Registry, v: Variant) -> int:
    """Write every drawing the theme draws; return the number of files."""
    files = 0
    for ctx, icons in reg.entries.items():
        for name, icon in icons.items():
            if not _draws(v, icon):
                continue
            for key, svg in _files(name, icon, v):
                _write(root, ctx, key, svg)
                files += 1
    return files


def build_variant(out: Path, reg: catalog.Registry, v: Variant) -> dict[str, int]:
    """Write one theme; return counts of files and links."""
    root = out / v.name
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    files = _write_drawings(root, reg, v)
    links = 0
    if v.name == BASE:
        drawn, linked = flag_theme.install(root)
        files, links = files + drawn, links + linked
    for path in brand.install(root, v.name, FULL_SIZES, tuple(f for f, _ in SYMBOLIC_SIZES)):
        files, links = (files, links + 1) if path.is_symlink() else (files + 1, links)
    for ctx, table in reg.aliases.items():  # after every context exists: aliases may cross contexts
        links += _link_aliases(root, ctx, table)
    _link_hidpi(root)
    _index(root, v)
    return {"files": files, "links": links}


def main() -> None:
    """Build every theme."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="themes")
    ap.add_argument("--only", default="", help="comma-separated theme names")
    args = ap.parse_args()
    reg = catalog.load()
    out = Path(args.out)
    only = set(filter(None, args.only.split(",")))
    for v in variants():
        if only and v.name not in only:
            continue
        counts = build_variant(out, reg, v)
        print(f"{v.name:24} {counts['files']:6} files {counts['links']:6} links")


if __name__ == "__main__":
    main()
