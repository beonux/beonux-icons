"""The Design System's own icons: ten Ceramic apps, seven folders, sixteen Symbols."""

from ..glyphs import core as G
from .spec import Icon, ceramic, folder, symbol

ENTRIES: dict[str, dict[str, Icon]] = {
    "apps": {
        "kitty": ceramic(G.TERMINAL, "neutral-dark", "Terminal"),
        "beonux-ctl": ceramic(G.SETTINGS, "neutral-light", "Settings"),
        "beonux-hardware": ceramic(G.HARDWARE, "neutral-mid", "Hardware"),
        "beonux-apps": ceramic(G.APPS, "coral", "Apps"),
        "beonux-power": ceramic(G.POWER, "amber", "Power Mode"),
        "beonux-security": ceramic(G.SECURITY, "green", "Security"),
        "beonux-updates": ceramic(G.UPDATES, "teal", "Updates"),
        "yazi": ceramic(G.FILES, "blue", "Files"),
        "helix": ceramic(G.EDITOR, "violet", "Editor"),
        "beonux-dotfiles": ceramic(G.DOTFILES, "magenta", "Dotfiles"),
    },
    "places": {
        "folder": folder(G.drawn(), "Folder", sym=G.SYM_FOLDER["folder"]),
        "folder-home": folder(G.FOLDER_HOME, "Home", native=True, sym=G.SYM_FOLDER["folder-home"]),
        "folder-code": folder(G.FOLDER_CODE, "Code", native=True, sym=G.SYM_FOLDER["folder-code"]),
        "folder-documents": folder(G.FOLDER_DOCUMENTS, "Documents", native=True, sym=G.SYM_FOLDER["folder-documents"]),
        "folder-download": folder(G.FOLDER_DOWNLOADS, "Downloads", native=True, sym=G.SYM_FOLDER["folder-download"]),
        "folder-music": folder(G.FOLDER_MUSIC, "Music", native=True, sym=G.SYM_FOLDER["folder-music"]),
        "folder-pictures": folder(G.FOLDER_PICTURES, "Pictures", native=True, sym=G.SYM_FOLDER["folder-pictures"]),
    },
    "status": {f"{k}": symbol(v, k.replace("-", " ").capitalize()) for k, v in G.SYM.items()},
}
