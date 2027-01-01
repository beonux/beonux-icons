"""Actions: toolbar and menu glyphs, every one a Symbol (actions are never tiles).

Every freedesktop action name, beonux's own (sharing, capture, niri), the
legacy GTK, GNOME, session and Cinnamon names as aliases, and the
keyboard-lock indicators. Mirrored ``-rtl`` forms come from
``rtl=True``; ``-symbolic`` forms are added by the build.
"""

from ..glyphs import actions_comm as C
from ..glyphs import actions_edit as E
from ..glyphs import actions_more as M
from ..glyphs import actions_nav as N
from ..glyphs import actions_niri as W
from .spec import Icon, symbol

# Glyphs whose meaning is directional in reading order.
RTL = frozenset(
    {
        "go-next",
        "go-previous",
        "go-first",
        "go-last",
        "go-jump",
        "pan-start",
        "pan-end",
        "view-left-pane",
        "view-right-pane",
        "view-wrapped",
        "edit-undo",
        "edit-redo",
        "edit-clear",
        "document-revert",
        "format-indent-more",
        "format-indent-less",
        "mail-reply-sender",
        "mail-reply-all",
        "mail-forward",
        "media-playback-start",
        "media-seek-forward",
        "media-seek-backward",
        "media-skip-forward",
        "media-skip-backward",
        "media-playlist-repeat",
        "media-playlist-repeat-song",
        "media-playlist-consecutive",
        "mail-send",
        "document-send",
        "system-log-out",
        "view-list",
        "view-compact",
        "view-sort-ascending",
        "view-sort-descending",
        "edit-clear-all",
        "insert-text",
        "sidebar-hide",
        "sidebar-hide-right",
        "external-link",
        "document-export",
    }
)

# GNOME's print window draws these, and keeps its icons when the theme changes.
EDGED = frozenset({"document-save"})

TITLES = {
    "go-jump": "Jump To",
    "pan-start": "Expand Start",
    "pan-end": "Expand End",
    "edit-find-replace": "Find and Replace",
    "document-save-as": "Save As",
    "help-info": "About",
    "help-faq": "Frequently Asked Questions",
    "mail-send-receive": "Send and Receive",
    "mail-mark-notjunk": "Mark as Not Junk",
    "keyboard-caps-lock": "Caps Lock On",
    "keyboard-caps-lock-off": "Caps Lock Off",
    "keyboard-num-lock": "Num Lock On",
    "keyboard-num-lock-off": "Num Lock Off",
    "keyboard-brightness": "Keyboard Brightness",
    "checkbox-checked": "Checked",
    # GTK puts it beside the chosen line of a list: a tick, without a box.
    "object-select": "Chosen",
    "document-export": "Export",
    "view-pip": "Picture in Picture",
    "pip-out": "Leave Picture in Picture",
    "niri-overview": "Overview",
    "window-float": "Toggle Floating",
    "window-consume": "Consume Window into Column",
    "window-expel": "Expel Window from Column",
    "color-select": "Pick Colour",
    "application-exit": "Quit",
}

_SYMBOL_GROUPS = (
    N.GO,
    N.WINDOWS,
    N.PANES,
    N.VIEWS,
    N.ZOOM,
    N.LISTS,
    N.OBJECTS,
    E.EDIT,
    E.DOCUMENT,
    E.FORMAT,
    E.INSERT,
    E.TOOLS,
    E.HELP,
    C.MAIL,
    C.PEOPLE,
    C.MEDIA,
    C.SYSTEM,
    C.SESSION,
    C.KEYS,
    M.MORE,
    W.NIRI,
)


def _title(name: str) -> str:
    if name in TITLES:
        return TITLES[name]
    words = name.split("-")
    if words[0] in {"edit", "go", "view", "format", "media", "object", "list", "document", "mail", "zoom"}:
        words = words[1:]
    return " ".join(words).replace("text ", "").capitalize()


def _build() -> dict[str, Icon]:
    out: dict[str, Icon] = {}
    for group in _SYMBOL_GROUPS:
        for name, glyph in group.items():
            out[name] = symbol(glyph, _title(name), rtl=name in RTL, edged=name in EDGED)
    return out


ENTRIES: dict[str, dict[str, Icon]] = {"actions": _build()}

ALIASES: dict[str, dict[str, str]] = {
    "actions": {
        # GTK stock and legacy names
        "gtk-cancel": "process-stop",
        "gtk-stop": "process-stop",
        "stock_stop": "process-stop",
        "stop": "process-stop",
        # the search lens is drawn once, by the Design System (status/search)
        "edit-find": "status/search",
        "gtk-find": "status/search",
        "help-about": "help-info",
        "folder-visiting": "document-open",
        "mail_spam": "mail-mark-junk",
        "stock_spam": "mail-mark-junk",
        "stock_mail-send-receive": "mail-send-receive",
        "view-sidebar-start": "view-left-pane",
        "view-sidebar-end": "view-right-pane",
        "system-search": "status/search",
        # Disks asks for this name where other apps ask for a gear
        "system-run": "status/settings",
        # GNOME / libadwaita names
        "sidebar-show": "view-left-pane",
        "sidebar-show-right": "view-right-pane",
        "split-view": "view-dual",
        "picture-in-picture": "view-pip",
        "pip-in": "view-pip",
        "open-in-new-window": "window-new",
        "adw-external-link": "external-link",
        "document-share": "share",
        "tags": "tag",
        "filter": "view-filter",
        "funnel": "view-filter",
        "object-lock": "status/changes-prevent",
        "object-unlock": "status/changes-allow",
        "color-picker": "color-select",
        "eyedropper": "color-select",
        "object-crop": "image-crop",
        "crop": "image-crop",
        "edit-rename": "document-rename",
        "rename": "document-rename",
        "screenshot": "screenshot-screen",
        "download": "document-save",
        "document-download": "document-save-as",
        "view-overview": "niri-overview",
        # Files brings drawings of its own for these, with heavier lines
        "arrow-next": "go-next",
        "cancel-operation": "process-stop",
        "cut": "edit-cut",
        "cut-large": "edit-cut",
        "edit-clear-rtl": "edit-clear",
        "file-operation-cancelled": "process-stop",
        "file-operation-finished": "object-select",
        "funnel-outline": "view-filter",
        "image-print": "devices/printer",
        "info-outline": "help-info",
        "nautilus-file-chooser-options": "status/settings",
        "nautilus-folder-search": "places/folder-saved-search",
        "nautilus-search-filters": "view-filter",
        "network-computer": "places/network-workgroup",
        "paper": "mimetypes/text-x-generic",
        "quotation": "mimetypes/text-x-generic",
        "remove-custom-icon": "edit-undo",
        "rich-text": "mimetypes/text-x-generic",
        # Cinnamon / XApp names kept as free aliases of beonux drawings
        "xapp-go-history-next": "go-next",
        "xapp-go-history-previous": "go-previous",
        "cinnamon-caps-lock": "keyboard-caps-lock",
        # Design Guidelines names (Icon name reference)
        "caps-lock": "keyboard-caps-lock",
        "send-to": "document-send",
        "cinnamon-caps-lock-off": "keyboard-caps-lock-off",
        "cinnamon-num-lock": "keyboard-num-lock",
        "cinnamon-num-lock-off": "keyboard-num-lock-off",
        # session managers (GNOME panel and session, Xfce)
        "gnome-panel-hibernate": "system-hibernate",
        "gnome-session-hibernate": "system-hibernate",
        "system-suspend-hibernate": "system-hibernate",
        "xfsm-hibernate": "system-hibernate",
        "gnome-panel-suspend": "system-suspend",
        "gnome-session-sleep": "system-suspend",
        "gnome-session-suspend": "system-suspend",
        "xfsm-suspend": "system-suspend",
        "xfsm-lock": "system-lock-screen",
        "xfsm-logout": "system-log-out",
        "org.xfce.panel.actions": "system-log-out",
        "xfsm-reboot": "system-reboot",
        "xfsm-shutdown": "system-shutdown",
    }
}
