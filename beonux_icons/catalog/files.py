"""Devices and places; mimetypes live in ``files_mime``.

Devices are plate-less satin-silver objects (the squircle is kept for
things you launch); places are folders (Desktop, Videos and Trash
included). Variant and legacy names are aliases of one canonical entry;
``context/name`` targets reuse a drawing from another context.
"""

from ..glyphs import core as G
from ..glyphs import devices as D
from ..glyphs import devices_more as E
from ..glyphs import places as P
from ..glyphs.base import drawn
from ..glyphs.status_shapes import STAR
from .files_mime import MIME_ALIASES, MIMETYPES, flip
from .spec import device, folder

DEVICES = {
    "ac-adapter": device(D.AC_ADAPTER, "AC Adapter"),
    "audio-card": device(D.AUDIO_CARD, "Sound Card"),
    "audio-earbuds": device(E.EARBUDS, "Earbuds"),
    "audio-headphones": device(D.AUDIO_HEADPHONES, "Headphones"),
    "audio-headset": device(D.AUDIO_HEADSET, "Headset"),
    "audio-input-microphone": device(E.MICROPHONE, "Microphone"),
    "audio-speakers": device(D.AUDIO_SPEAKERS, "Speakers"),
    "auth-fingerprint": device(E.FINGERPRINT, "Fingerprint Reader"),
    "battery": device(E.BATTERY, "Battery"),
    "camera-photo": device(D.CAMERA_PHOTO, "Camera"),
    "camera-video": device(D.CAMERA_VIDEO, "Video Camera"),
    "camera-web": device(D.CAMERA_WEB, "Webcam"),
    "computer": device(D.COMPUTER, "Computer"),
    "computer-laptop": device(D.COMPUTER_LAPTOP, "Laptop"),
    "dock-usbc": device(E.DOCK_USBC, "USB-C Dock"),
    "drive-harddisk": device(D.DRIVE_HARDDISK, "Hard Disk"),
    "drive-harddisk-nvme": device(E.DRIVE_NVME, "NVMe Drive"),
    "drive-harddisk-solidstate": device(D.DRIVE_SSD, "Solid State Drive"),
    "drive-multidisk": device(D.DRIVE_MULTIDISK, "Disk Array"),
    "drive-optical": device(D.DRIVE_OPTICAL, "Optical Drive"),
    "drive-removable-media": device(D.DRIVE_REMOVABLE, "External Drive"),
    "ebook-reader": device(D.EBOOK_READER, "E-book Reader"),
    "input-dialpad": device(D.INPUT_DIALPAD, "Dial Pad"),
    "input-gaming": device(D.INPUT_GAMING, "Game Controller"),
    "input-keyboard": device(D.INPUT_KEYBOARD, "Keyboard"),
    "input-mouse": device(D.INPUT_MOUSE, "Mouse"),
    "input-tablet": device(D.INPUT_TABLET, "Graphics Tablet"),
    "input-touchpad": device(D.INPUT_TOUCHPAD, "Touchpad"),
    "media-flash": device(D.MEDIA_FLASH, "Memory Card"),
    "media-floppy": device(D.MEDIA_FLOPPY, "Floppy Disk"),
    "media-optical": device(D.MEDIA_OPTICAL, "Optical Disc"),
    "media-removable": device(D.MEDIA_USB, "USB Stick"),
    "media-tape": device(D.MEDIA_TAPE, "Tape"),
    "modem": device(D.MODEM, "Modem"),
    "multimedia-player": device(D.MULTIMEDIA_PLAYER, "Media Player"),
    "network-router": device(E.NETWORK_ROUTER, "Router"),
    "network-server-nas": device(E.NETWORK_NAS, "Network Storage"),
    "network-wired": device(G.SYM["network-wired"], "Wired Network"),
    "phone": device(D.PHONE, "Phone"),
    "printer": device(D.PRINTER, "Printer", edged=True),
    "scanner": device(D.SCANNER, "Scanner"),
    "security-key": device(E.SECURITY_KEY, "Security Key"),
    "uninterruptible-power-supply": device(D.UPS, "UPS"),
    "video-card": device(E.VIDEO_CARD, "Graphics Card"),
    "video-display": device(D.VIDEO_DISPLAY, "Display"),
    "video-display-external": device(E.DISPLAY_EXTERNAL, "External Display"),
    "watch": device(E.WATCH, "Watch"),
}

DEVICE_ALIASES = flip(
    {
        "media-optical": (
            "drive-cdrom media-cdr media-cdrom media-cdrom-audio media-cdrw media-dvd media-dvdrw "
            "media-optical-cd-video media-optical-copy media-optical-dvd-video media-optical-video media-optical-bd "
            "media-optical-cd media-optical-cd-audio media-optical-dvd media-optical-recordable media-optical-blu-ray"
        ),
        "drive-harddisk": (
            "gnome-dev-harddisk gnome-dev-harddisk-1394 gtk-harddisk harddrive hdd_unmount yast_HD yast_idetude "
            "drive-harddisk-ieee1394 "
            "drive-harddisk-system"
        ),
        "drive-harddisk-nvme": "drive-harddisk-nvm drive-nvme",
        "drive-removable-media": "drive-harddisk-usb gnome-dev-harddisk-usb",
        "media-removable": "drive-removable-media-usb drive-removable-media-usb-pendrive media-memory",
        "input-mouse": "gnome-dev-mouse-ball gnome-dev-mouse-optical mouse xfce4-mouse yast_mouse",
        "audio-input-microphone": "input-audio-microphone gnome-stock-mic stock_mic",
        "audio-earbuds": "audio-headphones-earbuds earbuds",
        "auth-fingerprint": "fingerprint input-fingerprint",
        "camera-photo": "camera camera_unmount",
        "video-display": "chardevice cs-screen display xfce4-display monitor",
        "video-display-external": "video-display-secondary display-external",
        "video-card": "gpu video-card-symbolic-fallback",
        "computer": "gnome-dev-computer computer-desktop",
        "printer": "cups kjobviewer printer-remote printer-network printer1 printmgr stock_printers xfce-printer yast_printer",
        "network-router": "network-wireless gnome-dev-wavelan nm-device-wireless router",
        "network-wired": "gnome-dev-ethernet",
        "network-server-nas": "network-server-storage nas",
        "phone": "pda phone-apple-iphone smartphone",
        "security-key": "input-security-key auth-security-key",
        "watch": "smartwatch wearable",
        "dock-usbc": "dock docking-station",
        "status/network-vpn-connected": "network-vpn",
    }
)

PLACES = {
    "folder-videos": folder(P.VIDEOS, "Videos"),
    "user-desktop": folder(P.DESKTOP, "Desktop"),
    "folder-templates": folder(P.TEMPLATES, "Templates"),
    "folder-publicshare": folder(P.PUBLICSHARE, "Public"),
    "folder-recent": folder(P.RECENT, "Recent"),
    "folder-remote": folder(P.REMOTE, "Remote"),
    "folder-saved-search": folder(P.SAVED_SEARCH, "Saved Search"),
    "folder-projects": folder(P.PROJECTS, "Projects"),
    "folder-git": folder(P.GIT, "Git Repository"),
    "folder-screenshots": folder(P.SCREENSHOTS, "Screenshots"),
    "folder-games": folder(D.INPUT_GAMING, "Games"),
    "folder-locked": folder(G.SYM["lock"], "Encrypted"),
    "folder-starred": folder(drawn(fill=STAR), "Starred"),
    "folder-drag-accept": folder(P.DRAG_ACCEPT, "Drop Here", open_=True),
    "folder-open": folder(G.drawn(), "Open Folder", open_=True, sym=G.FOLDER_OPEN_OUTLINE),
    "user-trash": folder(P.TRASH, "Trash"),
    "user-trash-full": folder(P.TRASH_FULL, "Trash (Full)"),
    "user-bookmarks": folder(P.BOOKMARKS, "Bookmarks"),
    "network-workgroup": folder(G.SYM["network-wired"], "Network"),
    "network-server": folder(P.SERVER, "Server"),
}

PLACE_ALIASES = flip(
    {
        "folder": "gtk-directory inode-directory stock_folder org.xfce.panel.directorymenu folder-closed",
        "folder-home": "user-home folder_home gnome-fs-home",
        "folder-music": "library-music",
        "user-desktop": "desktop folder-desktop gnome-fs-desktop org.xfce.panel.showdesktop org.xfce.xfdesktop",
        "network-workgroup": "gtk-network org.xfce.gigolo folder-network",
        "user-bookmarks": "xapp-user-favorites folder-favorites bookmarks",
        "folder-remote": "folder-cloud folder-remote-share network-share folder-publicshare-remote",
        "folder-videos": "folder-video",
        "folder-projects": "folder-project folder-development",
        "folder-git": "folder-vcs folder-repository folder-github folder-gitlab",
        "folder-screenshots": "folder-pictures-screenshots",
        "folder-games": "folder-game",
        "folder-locked": "folder-encrypted folder-private folder-vault",
        "folder-starred": "folder-favorite folder-important",
        "user-trash": "emptytrash trashcan_empty gnome-stock-trash",
        "user-trash-full": "trashcan_full",
        "apps/yazi": (
            "system-file-manager Thunar athena file-manager kfm nautilus nautilus-actions-config-tool nemo "
            "org.xfce.filemanager org.xfce.thunar redhat-filemanager xfce-filemanager org.gnome.Nautilus org.kde.dolphin "
            "dolphin caja pcmanfm"
        ),
    }
)

ENTRIES = {"devices": DEVICES, "places": PLACES, "mimetypes": MIMETYPES}
ALIASES = {"devices": DEVICE_ALIASES, "places": PLACE_ALIASES, "mimetypes": MIME_ALIASES}
