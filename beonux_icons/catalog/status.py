"""Status, animations, emblems and emotes.

Panel indicators are Symbols (``-symbolic`` only); names a desktop asks
for in full colour are ``status`` entries inked in a status token:
critical for errors, warn for caution, ok for success, text-primary for
neutral state, accent only for favourites and new or unread items.
"""

from ..glyphs import core as C
from ..glyphs import status_emblems as E
from ..glyphs import status_faces as F
from ..glyphs import status_levels as L
from ..glyphs import status_misc as M
from ..glyphs import status_privacy as P
from ..glyphs import status_vpn as V
from ..glyphs import status_weather as W
from ..glyphs.base import drawn, poly
from ..glyphs.status_marks import LOCK, badge, slash
from .spec import Icon, emblem, status, symbol

OK, WARN, CRIT, TEXT, ACCENT = "status-ok", "status-warn", "status-critical", "text-primary", "accent"
STAR = "star"  # amber: palette.THEMES[*]["star"]


def _title(name: str) -> str:
    return name.replace("-", " ").capitalize()


def _sym(glyph, name: str, **kw) -> Icon:
    return symbol(glyph, _title(name), **kw)


def _st(glyph, token: str, name: str, **kw) -> Icon:
    return status(glyph, token, _title(name), **kw)


# --- battery ------------------------------------------------------------------
# Named levels carry full colour; numbered levels alias onto them where equal.
_BATTERY_NAMED = {"full": (100, TEXT), "good": (60, TEXT), "low": (20, WARN), "caution": (10, CRIT), "empty": (0, CRIT)}


def _battery() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    alias: dict[str, str] = {}
    named = {lvl: key for key, (lvl, _) in _BATTERY_NAMED.items()}
    for key, (lvl, token) in _BATTERY_NAMED.items():
        out[f"battery-{key}"] = _st(L.battery(lvl), token, f"battery-{key}")
        charging_token = WARN if token == CRIT else token
        out[f"battery-{key}-charging"] = _st(L.battery(lvl, "charging"), charging_token, f"battery-{key}-charging")
    for lvl in range(0, 101, 10):
        if lvl in named:
            alias[f"battery-level-{lvl}"] = f"battery-{named[lvl]}"
            alias[f"battery-level-{lvl}-charging"] = f"battery-{named[lvl]}-charging"
        else:
            out[f"battery-level-{lvl}"] = _sym(L.battery(lvl), f"battery-level-{lvl}")
            out[f"battery-level-{lvl}-charging"] = _sym(L.battery(lvl, "charging"), f"battery-level-{lvl}-charging")
    out["battery-full-charged"] = _st(L.battery(100, "charged"), OK, "battery-full-charged")
    out["battery-missing"] = _st(L.BATTERY_MISSING, TEXT, "battery-missing")
    alias["battery-level-100-charged"] = "battery-full-charged"
    return out, alias


# --- audio --------------------------------------------------------------------
def _audio() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    alias: dict[str, str] = {}
    for lvl in L.VOLUME_LEVELS:
        out[f"audio-volume-{lvl}"] = _st(L.volume(lvl), TEXT, f"audio-volume-{lvl}")
        out[f"microphone-sensitivity-{lvl}"] = _st(L.microphone(lvl), TEXT, f"microphone-sensitivity-{lvl}")
        alias[f"audio-status-volume-{lvl}"] = f"audio-volume-{lvl}"
        alias[f"audio-status-microphone-{lvl}"] = f"microphone-sensitivity-{lvl}"
        alias[f"audio-input-microphone-{lvl}"] = f"microphone-sensitivity-{lvl}"
    out["audio-volume-overamplified"] = _st(badge(C.SYM["audio-volume"], "plus"), WARN, "audio-volume-overamplified")
    alias["microphone-disabled"] = "microphone-sensitivity-muted"
    return out, alias


# --- wireless -------------------------------------------------------------------
_NM_LEVEL = dict(zip(("00", "25", "50", "75", "100"), L.WIFI_LEVELS, strict=True))


def _wireless() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    alias: dict[str, str] = {}
    for lvl in L.WIFI_LEVELS:
        name = f"network-wireless-signal-{lvl}"
        out[name] = _sym(L.wireless(lvl), name)
        out[f"{name}-secure"] = _sym(L.wireless(lvl, secure=True), f"{name}-secure")
    for pct, lvl in [*_NM_LEVEL.items(), ("0", "none")]:
        if pct != "0":
            out[f"nm-signal-{pct}"] = _st(L.wireless(lvl), TEXT, f"nm-signal-{pct}")
        alias[f"status-nm-signal-{pct}"] = f"network-wireless-signal-{lvl}"
        alias[f"status-nm-signal-{pct}-secure"] = f"network-wireless-signal-{lvl}-secure"
    out["network-wireless-acquiring"] = _sym(L.wireless_state("acquiring"), "network-wireless-acquiring")
    out["network-wireless-no-route"] = _sym(L.wireless_state("no-route"), "network-wireless-no-route")
    out["network-wireless-hotspot"] = _sym(L.HOTSPOT, "network-wireless-hotspot")
    out["network-wireless-offline"] = _st(L.wireless_state("offline"), TEXT, "network-wireless-offline")
    out["network-wireless-encrypted"] = _st(L.wireless_state("encrypted"), TEXT, "network-wireless-encrypted")
    for name in (
        "network-wireless-disabled",
        "network-wireless-hardware-disabled",
        "notification-network-wireless-disconnected",
    ):
        alias[name] = "network-wireless-offline"
    alias["network-wireless-connected"] = "network-wireless-signal-excellent"
    for name in ("status-nm-device-wireless", "notification-network-wireless", "notification-wifi-enabled"):
        alias[name] = "nm-signal-100"
    return out, alias


# --- wired, transfer, vpn -------------------------------------------------------
def _wired() -> tuple[dict[str, Icon], dict[str, str]]:
    out = {
        "nm-device-wired": _st(C.SYM["network-wired"], TEXT, "nm-device-wired"),
        "network-offline": _st(M.NETWORK_OFFLINE, TEXT, "network-offline"),
        "network-error": _st(M.NETWORK_ERROR, CRIT, "network-error"),
        "status-nm-device-wired-secure": _sym(M.WIRED_SECURE, "status-nm-device-wired-secure"),
        "status-nm-device-wired-secureoffline": _sym(M.WIRED_SECURE_OFFLINE, "status-nm-device-wired-secureoffline"),
        "status-nm-device-wired-autoip": _sym(M.WIRED_AUTOIP, "status-nm-device-wired-autoip"),
        "status-nm-adhoc": _sym(M.ADHOC, "status-nm-adhoc"),
        "network-idle": _st(M.transfer(False, False), TEXT, "network-idle"),
        "network-transmit": _st(M.transfer(True, False), TEXT, "network-transmit"),
        "network-receive": _st(M.transfer(False, True), TEXT, "network-receive"),
        "network-transmit-receive": _st(M.transfer(True, True), TEXT, "network-transmit-receive"),
        "network-vpn-connected": _sym(V.VPN, "network-vpn-connected"),
        "network-vpn-acquiring": _sym(V.VPN_ACQUIRING, "network-vpn-acquiring"),
        "network-vpn-error": _st(V.VPN_ERROR, CRIT, "network-vpn-error"),
        "network-vpn-disabled": _sym(V.VPN_DISABLED, "network-vpn-disabled"),
        "status-nm-secure-lock": _sym(LOCK, "status-nm-secure-lock"),
    }
    alias = {
        "status-nm-device-wired": "nm-device-wired",
        "notification-network-wired": "nm-device-wired",
        "notification-network-ethernet-connected": "nm-device-wired",
        "network-wired-disconnected": "network-offline",
        "notification-network-ethernet-disconnected": "network-offline",
        "nm-no-connection": "network-offline",
        "status-nm-no-connection": "network-offline",
        "status-nm-vpn-lock": "status-nm-secure-lock",
        "status-nm-vpn-active-lock": "status-nm-secure-lock",
        "status-nm-vpn-standalone-lock": "network-vpn-connected",
        "network-vpn-no-route": "network-vpn-error",
        "vpn-error": "network-vpn-error",
        "network-vpn-disconnected": "network-vpn-disabled",
    }
    return out, alias


# --- cellular -------------------------------------------------------------------
_TECH = {
    "2g": ("gprs", "edge", "cdma-1x"),
    "3g": ("umts", "evdo", "hspa"),
    "4g": ("lte",),
    "5g": (),
}
_ROAM = drawn(line=("M14.8 18.5H21", poly(18.4, 15.9, 21, 18.5, 18.4, 21.1)))  # away from the home network


def _cellular() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    alias: dict[str, str] = {}
    for lit, lvl in enumerate(L.WIFI_LEVELS):
        out[f"network-cellular-signal-{lvl}"] = _sym(L.cellular(lit), f"network-cellular-signal-{lvl}")
    out["network-cellular-acquiring"] = _sym(L.cellular_state("acquiring"), "network-cellular-acquiring")
    out["network-cellular-no-route"] = _sym(L.cellular_state("no-route"), "network-cellular-no-route")
    out["network-cellular-offline"] = _st(L.cellular_state("offline"), TEXT, "network-cellular-offline")
    out["network-cellular-connected"] = _st(L.cellular_state("connected"), TEXT, "network-cellular-connected")
    out["status-nm-wwan-tower"] = _sym(L.TOWER, "status-nm-wwan-tower")
    out["status-nm-mb-roam"] = _sym(badge(L.cellular(4), _ROAM), "status-nm-mb-roam")
    for gen, (tech, techs) in enumerate(_TECH.items(), start=1):
        out[f"network-cellular-{tech}"] = _sym(L.generation(gen), f"network-cellular-{tech}")
        alias[f"status-nm-tech-{tech}"] = f"network-cellular-{tech}"
        for t in techs:
            alias[f"network-cellular-{t}"] = f"network-cellular-{tech}"
            alias[f"status-nm-tech-{t}"] = f"network-cellular-{tech}"
    for name in ("network-cellular-disabled", "network-cellular-hardware-disabled", "notification-gsm-disconnected"):
        alias[name] = "network-cellular-offline"
    for name in ("nm-device-wwan", "status-nm-device-wwan", "notification-gsm-connected"):
        alias[name] = "network-cellular-connected"
    return out, alias


# --- dialogs, security, presence, misc --------------------------------------------
_DIALOG_ALIASES = {
    "dialog-error": ("aptdaemon-error", "error", "gtk-dialog-error", "messagebox_critical", "stock_dialog-error"),
    "dialog-information": ("dialog-info", "gtk-dialog-info", "info", "messagebox_info", "stock_dialog-info"),
    "dialog-question": ("gtk-dialog-question", "stock_dialog-question"),
    "dialog-warning": ("gtk-dialog-warning", "important", "messagebox_warning", "stock_dialog-warning"),
}

_COLOURED = {
    "dialog-error": (M.ERROR, CRIT),
    "dialog-warning": (M.WARNING, WARN),
    "dialog-information": (M.INFO, TEXT),
    "dialog-question": (M.QUESTION, TEXT),
    "dialog-password": (M.PASSWORD, TEXT),
    "security-high": (M.SECURITY_HIGH, OK),
    "security-medium": (M.SECURITY_MEDIUM, WARN),
    "security-low": (M.SECURITY_LOW, CRIT),
    "starred": (M.STARRED, STAR),
    "non-starred": (M.NON_STARRED, TEXT),
    "user-available": (M.AVAILABLE, OK),
    "user-away": (M.AWAY, WARN),
    "user-idle": (M.IDLE, WARN),
    "user-busy": (M.BUSY, CRIT),
    "user-invisible": (M.INVISIBLE, TEXT),
    "user-offline": (M.OFFLINE, TEXT),
    "computer-fail": (M.COMPUTER_FAIL, CRIT),
    "image-loading": (M.IMAGE_LOADING, TEXT),
    "image-missing": (M.IMAGE_MISSING, TEXT),
    "changes-allow": (M.UNLOCKED, TEXT),
    "changes-prevent": (M.LOCKED, TEXT),
    "appointment-soon": (M.CLOCK, TEXT),
    "appointment-missed": (badge(M.CLOCK, "alert"), WARN),
    "task-due": (badge(M.TASK, "clock"), WARN),
    "task-past-due": (badge(M.TASK, "alert"), CRIT),
    "mail-unread": (M.ENVELOPE, ACCENT),
    "mail-read": (M.ENVELOPE_OPEN, TEXT),
    "mail-replied": (badge(M.ENVELOPE, M.REPLY), TEXT),
    "mail-signed": (badge(M.ENVELOPE, M.SEAL), TEXT),
    "mail-signed-verified": (badge(M.ENVELOPE, "check"), OK),
    "mail-attachment": (M.PAPERCLIP, TEXT),
    "printer-printing": (M.PRINTER_PRINTING, TEXT),
    "printer-error": (badge(M.PRINTER, "alert"), CRIT),
    "sync-synchronizing": (M.SYNC, TEXT),
    "sync-error": (badge(M.SYNC, "alert"), CRIT),
    "trophy-gold": (M.trophy(1), TEXT),
    "trophy-silver": (M.trophy(2), TEXT),
    "trophy-bronze": (M.trophy(3), TEXT),
    "weather-clear": (W.CLEAR, TEXT),
    "weather-clear-night": (W.CLEAR_NIGHT, TEXT),
    "weather-few-clouds": (W.FEW_CLOUDS, TEXT),
    "weather-few-clouds-night": (W.FEW_CLOUDS_NIGHT, TEXT),
    "weather-overcast": (W.OVERCAST, TEXT),
    "weather-fog": (W.FOG, TEXT),
    "weather-showers": (W.SHOWERS, TEXT),
    "weather-showers-scattered": (W.SHOWERS_SCATTERED, TEXT),
    "weather-snow": (W.SNOW, TEXT),
    "weather-storm": (W.STORM, TEXT),
    "weather-severe-alert": (W.SEVERE, WARN),
    # privacy indicators: always coloured, one silhouette each
    "camera-in-use": (P.CAMERA_IN_USE, OK),
    "microphone-in-use": (P.MICROPHONE_IN_USE, WARN),
    "screen-recording": (P.SCREEN_RECORDING, CRIT),
    "screen-sharing": (P.SCREEN_SHARING, WARN),
    "location-in-use": (P.LOCATION_IN_USE, WARN),
    # system state
    "update-available": (P.UPDATE_AVAILABLE, ACCENT),
    "restart-required": (P.RESTART_REQUIRED, WARN),
    "update-rolled-back": (P.UPDATE_ROLLED_BACK, WARN),
    "verification-failed": (P.VERIFICATION_FAILED, CRIT),
    "secure-boot-off": (P.SECURE_BOOT_OFF, WARN),
    "firewall-blocked": (P.FIREWALL_BLOCKED, CRIT),
    "thermal-warning": (P.THERMAL_WARNING, WARN),
}

_SYMBOLS = {
    "bookmark-missing": M.BOOKMARK_MISSING,
    "night-light": drawn(fill=M.MOON),
    "night-light-disabled": slash(drawn(fill=M.MOON)),
    "airplane-mode": M.AIRPLANE,
    "bluetooth-disabled": slash(C.SYM["bluetooth"]),
    "bluetooth-acquiring": badge(C.SYM["bluetooth"], "ellipsis"),
    "location-services-disabled": slash(M.PIN),
    "power-profile-balanced": M.POWER_BALANCED,
    "power-profile-power-saver": M.POWER_SAVER,
    "do-not-disturb": M.NOTIFICATIONS_OFF,
    "keyboard-layout": P.KEYBOARD_LAYOUT,
    "headphones-connected": P.HEADPHONES,
    "process-working": L.spinner(),
}

_MISC_ALIASES = {
    "channel-secure": "changes-prevent",
    "channel-insecure": "changes-allow",
    "redshift-status-on": "night-light",
    "redshift-status-off": "night-light-disabled",
    "nemo-bookmark-not-found": "bookmark-missing",
    "location-services-active": "location-in-use",
    "notifications-disabled": "do-not-disturb",
    "input-keyboard-layout": "keyboard-layout",
    "audio-input-microphone-in-use": "microphone-in-use",
    "system-reboot-required": "restart-required",
    "temperature-high": "thermal-warning",
    # one drawing, many names: core Symbols and actions own these
    "bluetooth-active": "bluetooth",
    "power-profile-performance": "power-mode",
    "display-brightness": "brightness",
}

_BATTERY_TOKEN = {"full": TEXT, "good": TEXT, "low": WARN, "empty": CRIT}


def _peripherals() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    for device in ("headphones", "mouse", "keyboard"):
        for level, token in _BATTERY_TOKEN.items():
            name = f"battery-{device}-{level}"
            out[name] = _st(P.peripheral_battery(device, level), token, name)
    return out, {}


def _status() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {name: _st(gl, tok, name) for name, (gl, tok) in _COLOURED.items()}
    out["semi-starred"] = _st(M.SEMI_STARRED, STAR, "semi-starred", rtl=True)
    out.update({name: _sym(gl, name) for name, gl in _SYMBOLS.items()})
    alias = dict(_MISC_ALIASES)
    for target, names in _DIALOG_ALIASES.items():
        alias.update(dict.fromkeys(names, target))
    for part in (_battery, _audio, _wireless, _wired, _cellular, _peripherals):
        o, a = part()
        out.update(o)
        alias.update(a)
    return out, alias


_WIFI_FRAMES = 11


# --- animations -------------------------------------------------------------------
def _animations() -> tuple[dict[str, Icon], dict[str, str]]:
    out: dict[str, Icon] = {}
    alias: dict[str, str] = {}
    for i in range(1, _WIFI_FRAMES + 1):
        name = f"status-nm-stage01-connecting{i:02d}"
        if i == _WIFI_FRAMES:  # the last frame is the full signal
            alias[name] = "status/network-wireless-signal-excellent"
        else:
            out[name] = _sym(L.connecting(i), name)
        for stage in ("02", "03"):
            alias[f"status-nm-stage{stage}-connecting{i:02d}"] = alias.get(name, name)
    for i in range(1, 14):
        name = f"status-nm-vpn-connecting{i:02d}"
        out[name] = _sym(V.vpn_frame(i), name)
    alias["status-nm-vpn-connecting14"] = "status/network-vpn-connected"  # the traced shield, complete
    return out, alias


# --- emblems and emotes -------------------------------------------------------------
# White glyph on the disc must reach 3:1 in both themes. The dark status
# tokens are pale (white on them is under 3:1), so status meanings use the
# matching hue family: ok -> green, warn -> amber, critical -> coral,
# accent -> violet.
_EMBLEMS = {
    "emblem-default": (E.DEFAULT, "status-ok"),
    "emblem-important": (E.IMPORTANT, "status-warn"),
    "emblem-urgent": (E.URGENT, "status-critical"),
    "emblem-unreadable": (E.UNREADABLE, "status-critical"),
    "emblem-readonly": (E.READONLY, "neutral-mid"),
    "emblem-favorite": (E.FAVORITE, "accent"),
    "emblem-new": (E.NEW, "accent"),
    "emblem-synchronizing": (E.SYNCHRONIZING, "teal"),
    "emblem-shared": (E.SHARED, "green"),
    "emblem-symbolic-link": (E.SYMLINK, "neutral-mid"),
    "emblem-system": (E.SYSTEM, "neutral-dark"),
    "emblem-web": (E.WEB, "blue"),
    "emblem-mail": (E.MAIL, "teal"),
    "emblem-package": (E.PACKAGE, "coral"),
    "emblem-photos": (E.PHOTOS, "magenta"),
    "emblem-documents": (E.DOCUMENTS, "blue"),
    "emblem-downloads": (E.DOWNLOADS, "blue"),
    "emblem-desktop": (E.DESKTOP, "blue"),
    "emblem-generic": (E.GENERIC, "neutral-mid"),
    "emblem-music": (E.MUSIC, "purple"),
    "emblem-videos": (E.VIDEOS, "purple"),
}

_FACES = {
    "face-smile": F.SMILE_FACE,
    "face-smile-big": F.SMILE_BIG,
    "face-laugh": F.LAUGH,
    "face-plain": F.PLAIN,
    "face-sad": F.SAD,
    "face-crying": F.CRYING,
    "face-wink": F.WINK,
    "face-kiss": F.KISS,
    "face-raspberry": F.RASPBERRY,
    "face-surprise": F.SURPRISE,
    "face-uncertain": F.UNCERTAIN,
    "face-worried": F.WORRIED,
    "face-angry": F.ANGRY,
    "face-smirk": F.SMIRK,
    "face-sick": F.SICK,
    "face-tired": F.TIRED,
    "face-yawn": F.YAWN,
    "face-embarrassed": F.EMBARRASSED,
    "face-shutmouth": F.SHUT_MOUTH,
    "face-glasses": F.GLASSES,
    "face-cool": F.COOL,
    "face-angel": F.ANGEL,
    "face-devilish": F.DEVILISH,
    "face-monkey": F.MONKEY,
    "emote-love": F.LOVE,
}

_STATUS, _STATUS_ALIASES = _status()
_ANIM, _ANIM_ALIASES = _animations()

ENTRIES: dict[str, dict[str, Icon]] = {
    "status": _STATUS,
    "animations": _ANIM,
    "emblems": {name: emblem(gl, hue, _title(name)) for name, (gl, hue) in _EMBLEMS.items()},
    "emotes": {name: _sym(gl, name) for name, gl in _FACES.items()},
}

ALIASES: dict[str, dict[str, str]] = {
    "status": _STATUS_ALIASES,
    "animations": _ANIM_ALIASES,
    "emblems": {
        "emblem-ok": "emblem-default",
        # Files asks for these, and has drawings of its own with heavier lines
        "emblem-not-accessible": "emblem-unreadable",
        "not-accessible": "emblem-unreadable",
        "readonly": "emblem-readonly",
        "symbolic-link": "emblem-symbolic-link",
    },
    "emotes": {},
}
