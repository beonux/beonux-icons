"""Icons the desktop shell needs beyond the freedesktop names.

Off states cross the drawing they turn off (``status_marks.slash``).
"""

from ..glyphs import shell_kit as K
from ..glyphs.actions_kit import FOLDER, LENS, flip, shift, turn
from ..glyphs.apps_system import USB_STICK, USER
from ..glyphs.base import drawn
from ..glyphs.devices import INPUT_TOUCHPAD
from ..glyphs.devices_more import FINGERPRINT
from ..glyphs.status_emblems import MUSIC
from ..glyphs.status_marks import slash
from ..glyphs.status_misc import AIRPLANE
from ..glyphs.symbols_web import CLOUD
from .actions import ENTRIES as ACTIONS
from .spec import symbol

ENTRIES = {
    "actions": {
        "pointer": symbol(K.POINTER, "Pointer"),
        "touch": symbol(K.TOUCH, "Touch"),
        "shapes": symbol(K.SHAPES, "Shapes"),
        "link": symbol(K.LINK, "Link"),
        "link-off": symbol(slash(K.LINK), "Link off"),
        "blocked": symbol(K.BLOCKED, "Blocked"),
        "add-circle": symbol(K.ADD_CIRCLE, "Add"),
        "contact-remove": symbol(K.PERSON_REMOVE, "Remove contact"),
        "effect-blur": symbol(K.BLUR, "Blur"),
        "effect-motion": symbol(K.MOTION, "Motion"),
        "brush": symbol(K.BRUSH, "Brush"),
        "sparkle": symbol(K.SPARKLE, "Sparkle"),
        "drop": symbol(K.DROP, "Drop"),
        "border": symbol(K.BORDER, "Border"),
        "padding": symbol(K.PADDING, "Padding"),
        "width": symbol(K.WIDTH, "Width"),
        "height": symbol(K.HEIGHT, "Height"),
        "move": symbol(K.MOVE, "Move"),
        "go-up-right": symbol(K.NORTH_EAST, "Up and right"),
        "go-up-left": symbol(flip(K.NORTH_EAST), "Up and left"),
        "go-down-right": symbol(flip(K.NORTH_EAST, vertical=True), "Down and right"),
        "go-down-left": symbol(turn(K.NORTH_EAST, 2), "Down and left"),
        "aspect-ratio": symbol(K.ASPECT, "Aspect ratio"),
        "corner-radius": symbol(K.CORNER, "Corner radius"),
        "align-horizontal-center": symbol(K.ALIGN_CENTRE, "Centre horizontally"),
        "align-vertical-center": symbol(K.ALIGN_MIDDLE, "Centre vertically"),
        "unfold-more": symbol(K.UNFOLD, "Expand"),
        "unfold-less": symbol(K.FOLD, "Collapse"),
        "key-return": symbol(K.RETURN, "Return key"),
        "key-space": symbol(K.SPACE, "Space bar"),
        "qr-code": symbol(K.QR, "QR code"),
        "percent": symbol(K.PERCENT, "Percent"),
        "switch-on": symbol(K.SWITCH_ON, "On"),
        "switch-off": symbol(K.SWITCH_OFF, "Off"),
        "cloud-download": symbol(K.CLOUD_DOWNLOAD, "Download from the cloud"),
        "cloud-off": symbol(slash(CLOUD), "Cloud off"),
        "folder-off": symbol(slash(drawn(fill=FOLDER)), "No folder"),
        "search-off": symbol(slash(drawn(line=LENS)), "Search off"),
        "music-off": symbol(slash(MUSIC), "Music off"),
        "fingerprint-off": symbol(slash(FINGERPRINT), "Fingerprint off"),
        "touchpad-off": symbol(slash(INPUT_TOUCHPAD), "Touchpad off"),
        "usb-off": symbol(slash(USB_STICK), "USB off"),
        "view-pin-off": symbol(slash(ACTIONS["actions"]["view-pin"].glyph), "Unpin"),
        "explore": symbol(K.COMPASS, "Explore"),
        "announcement": symbol(K.MEGAPHONE, "Announcement"),
        "celebration": symbol(K.PARTY, "Celebration"),
        "cake": symbol(K.CAKE, "Cake"),
        "paw": symbol(K.PAW, "Pets"),
        "flame": symbol(K.FLAME, "Flame"),
        "gem": symbol(K.GEM, "Gem"),
    },
    "status": {
        "airplane-mode-disabled": symbol(slash(AIRPLANE), "Aeroplane mode off"),
        "user-disabled": symbol(slash(shift(USER, 0, -0.5)), "User off"),
        "sunrise": symbol(K.SUNRISE, "Sunrise"),
        "sunset": symbol(K.SUNSET, "Sunset"),
        "moon-new": symbol(K.MOON_NEW, "New moon"),
        "moon-waxing-crescent": symbol(K.MOON_CRESCENT, "Waxing crescent moon"),
        "moon-first-quarter": symbol(K.MOON_QUARTER, "First quarter moon"),
        "moon-waxing-gibbous": symbol(K.MOON_GIBBOUS, "Waxing gibbous moon"),
        "moon-full": symbol(K.MOON_FULL, "Full moon"),
        "moon-waning-gibbous": symbol(flip(K.MOON_GIBBOUS), "Waning gibbous moon"),
        "moon-last-quarter": symbol(flip(K.MOON_QUARTER), "Last quarter moon"),
        "moon-waning-crescent": symbol(flip(K.MOON_CRESCENT), "Waning crescent moon"),
    },
}
