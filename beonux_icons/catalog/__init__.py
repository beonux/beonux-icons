"""Merge every area catalogue into one checked registry."""

from __future__ import annotations

import importlib
from dataclasses import dataclass, field

from .spec import CONTEXTS, KINDS, Icon

# Areas load first; the Design System's own names (core) fill in whatever no
# area claimed, so a freedesktop context owner (e.g. actions/window-close)
# keeps the name while core's identical glyph is not registered twice.
AREAS = ("actions", "status", "apps", "files", "symbols", "shell", "core")


@dataclass
class Registry:
    """All icons and aliases, keyed by context."""

    entries: dict[str, dict[str, Icon]] = field(default_factory=dict)
    aliases: dict[str, dict[str, str]] = field(default_factory=dict)
    owner: dict[str, str] = field(default_factory=dict)

    def names(self) -> set[str]:
        """Every base name, canonical or alias, in any context."""
        out: set[str] = set()
        for ctx in self.entries.values():
            out.update(ctx)
        for ctx in self.aliases.values():
            out.update(ctx)
        return out


class CatalogError(ValueError):
    """A catalogue breaks the contract."""


def _check_entry(area: str, name: str, icon: Icon) -> None:
    if icon.kind not in KINDS:
        raise CatalogError(f"{area}: {name}: unknown kind {icon.kind!r}")
    if name.endswith("-symbolic") or (name.endswith("-rtl") and icon.rtl):
        raise CatalogError(f"{area}: {name}: register the base name; the build adds suffixes")


def _claim(reg: Registry, area: str, name: str) -> bool:
    """Record `area` as the owner of `name`; False when core yields to an area."""
    if name in reg.owner:
        if area == "core":
            return False
        raise CatalogError(f"{area}: {name} already registered by {reg.owner[name]}")
    reg.owner[name] = area
    return True


def _add_entries(reg: Registry, area: str, entries: dict[str, dict[str, Icon]]) -> None:
    for ctx, icons in entries.items():
        if ctx not in CONTEXTS:
            raise CatalogError(f"{area}: unknown context {ctx!r}")
        for name, icon in icons.items():
            _check_entry(area, name, icon)
            if _claim(reg, area, name):
                reg.entries.setdefault(ctx, {})[name] = icon


def _add_aliases(reg: Registry, area: str, aliases: dict[str, dict[str, str]]) -> None:
    for ctx, table in aliases.items():
        for alias, target in table.items():
            if alias in reg.owner:
                continue  # a drawn icon always wins over an alias of the same name
            reg.owner[alias] = area
            reg.aliases.setdefault(ctx, {})[alias] = target


def _follow(reg: Registry, ctx: str, alias: str, first: str) -> str:
    """The drawn icon an alias chain in `ctx` ends at."""
    table, drawn = reg.aliases[ctx], reg.entries.get(ctx, {})
    seen, target = {alias}, first
    while target in table and target not in drawn:
        if target in seen:
            raise CatalogError(f"{ctx}: alias loop through {alias}")
        seen.add(target)
        target = table[target]
    if target not in drawn:
        raise CatalogError(f"{ctx}: alias {alias} -> {target}: no such icon in {ctx}")
    return target


def _resolve(reg: Registry) -> None:
    """Point every alias at a canonical entry.

    A target is a name in the alias's own context, or ``context/name`` for
    one drawing answering in two contexts (``places/system-file-manager``
    -> ``apps/yazi``): one source, never two drawings that can drift.
    """
    for ctx, table in reg.aliases.items():
        for alias, first in list(table.items()):
            if "/" not in first:
                table[alias] = _follow(reg, ctx, alias, first)
                continue
            other, name = first.split("/", 1)
            if name not in reg.entries.get(other, {}):
                raise CatalogError(f"{ctx}: alias {alias} -> {first}: no such icon")


def load(areas: tuple[str, ...] = AREAS) -> Registry:
    """Import every available area catalogue and merge it."""
    reg = Registry()
    modules = []
    for area in areas:
        try:
            modules.append((area, importlib.import_module(f"{__name__}.{area}")))
        except ModuleNotFoundError as exc:
            if exc.name != f"{__name__}.{area}":
                raise
    for area, mod in modules:
        _add_entries(reg, area, mod.ENTRIES)
    for area, mod in modules:
        _add_aliases(reg, area, getattr(mod, "ALIASES", {}))
    _resolve(reg)
    return reg
