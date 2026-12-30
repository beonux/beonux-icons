"""Functional apps, Settings panes and menu categories.

Ceramic tiles are only for what you launch: functional apps and menu
categories. Settings panes are badges (a white Symbol on a flat hue
squircle, the Settings sidebar style). Only apps whose identity is their
function are drawn; each canonical entry carries the app IDs of the
utilities that do that job as aliases. Brand and product identities,
including the GNOME games, keep their own artwork on the neutral plate
(docs/PLATED-APPS.md lists them and the rule). The Design System's own
apps (kitty, beonux-ctl, beonux-apps...) live in `core` and are aliased
here, never drawn twice.
"""

from ..glyphs import apps_beonux as B
from ..glyphs import apps_games as GA
from ..glyphs import apps_system as S
from ..glyphs import apps_tools as T
from ..glyphs import categories as C
from ..glyphs import core as G
from ..glyphs import shell_kit as K
from ..glyphs.base import drawn
from .spec import Icon, badge, ceramic

# Functional apps: name -> (glyph, hue by meaning, title).
_APPS = {
    "accessories-calculator": (T.CALCULATOR, "lime", "Calculator"),
    "accessories-camera": (T.CAMERA, "magenta", "Camera"),
    "accessories-character-map": (T.CHARACTER_MAP, "magenta", "Characters"),
    "accessories-clipboard": (T.CLIPBOARD, "teal", "Clipboard"),
    "accessories-dictionary": (T.DICTIONARY, "lime", "Dictionary"),
    "accessories-document-viewer": (T.DOCUMENT_VIEWER, "blue", "Document Viewer"),
    "accessories-media-converter": (T.CONVERT, "purple", "Media Converter"),
    "accessories-painting": (T.PAINT_PALETTE, "magenta", "Painting"),
    "accessories-podcast": (T.PODCAST, "purple", "Podcasts"),
    "accessories-system-cleaner": (S.CLEANER, "green", "System Cleaner"),
    "accessories-text-editor": (T.TEXT_EDITOR, "violet", "Text Editor"),
    "addressbook": (T.CONTACTS, "teal", "Contacts"),
    "archive-manager": (T.ARCHIVE, "blue", "Archive Manager"),
    "calendar": (T.CALENDAR, "amber", "Calendar"),
    "clock": (T.CLOCK, "amber", "Clocks"),
    "caffeine": (T.CUP, "amber", "Keep Awake"),
    "gnome-break-timer": (T.HOURGLASS, "amber", "Break Timer"),
    "hamster": (T.STOPWATCH, "amber", "Time Tracker"),
    "gnome-weather": (T.WEATHER, "amber", "Weather"),
    "notes": (T.NOTES, "violet", "Notes"),
    "gnome-todo": (T.TODO, "green", "To Do"),
    "gcolor2": (T.COLOUR_PICKER, "magenta", "Colour Picker"),
    "screenruler": (T.RULER, "magenta", "Screen Ruler"),
    "gnome-screenshot": (T.SCREENSHOT, "magenta", "Screenshot"),
    "gtk-recordmydesktop": (S.SCREEN_RECORDER, "purple", "Screen Recorder"),
    "desktop-magnifier": (S.MAGNIFIER, "blue", "Magnifier"),
    "onboard": (S.SCREEN_KEYBOARD, "blue", "Screen Keyboard"),
    "font-viewer": (T.FONT, "magenta", "Fonts"),
    "gnome-books": (T.BOOK_OPEN, "lime", "Books"),
    "maps": (T.MAP, "blue", "Maps"),
    "earth": (T.DESK_GLOBE, "lime", "Globe"),
    "system-help": (T.HELP, "blue", "Help"),
    "internet-web-browser": (T.GLOBE, "blue", "Web Browser"),
    "internet-mail": (T.MAIL, "blue", "Mail"),
    "internet-news-reader": (T.NEWSPAPER, "blue", "News"),
    "internet-telephony": (T.PHONE, "teal", "Calls"),
    "remote-desktop": (S.REMOTE_DESKTOP, "teal", "Remote Desktop"),
    "gnome-nettool": (T.PULSE_LINK, "teal", "Network Tools"),
    "transmission": (T.MAGNET, "teal", "Torrents"),
    "blueman": (G.SYM["bluetooth"], "teal", "Bluetooth"),
    "deja-dup": (T.BACKUP, "teal", "Backups"),
    "multimedia-audio-player": (T.MUSIC, "purple", "Music"),
    "multimedia-video-player": (T.VIDEO, "purple", "Videos"),
    "multimedia-photo-viewer": (T.PHOTO, "magenta", "Image Viewer"),
    "gnome-photos": (T.PHOTO_STACK, "magenta", "Photos"),
    "video-editor": (T.VIDEO_EDITOR, "purple", "Video Editor"),
    "audio-equalizer": (T.EQUALIZER, "purple", "Equalizer"),
    "gnome-sound-recorder": (G.SYM["microphone"], "purple", "Sound Recorder"),
    "gnome-subtitles": (T.SUBTITLES, "purple", "Subtitles"),
    "disk-burner": (S.DISC, "purple", "Disc Burner"),
    "gitg": (T.GIT, "violet", "Git"),
    "meld": (T.DIFF, "violet", "Compare"),
    "ghex": (T.HEX, "violet", "Hex Editor"),
    "devhelp": (T.DEV_BOOK, "violet", "Developer Docs"),
    "passwords": (T.PASSWORD, "green", "Passwords"),
    "gnupg": (T.KEY, "green", "Encryption Keys"),
    "firewall": (S.FIREWALL, "green", "Firewall"),
    "system-software-install": (T.STORE_BAG, "coral", "Software"),
    "system-software-package-manager": (S.PACKAGE, "teal", "Package Manager"),
    "catfish": (G.SYM["search"], "blue", "File Search"),
    "extensions": (S.PLUG, "coral", "Extensions"),
    "utilities-system-monitor": (S.SYSTEM_MONITOR, "neutral-dark", "System Monitor"),
    "logviewer": (S.LOG, "neutral-dark", "Logs"),
    "system-error": (S.BUG, "coral", "Problem Reporting"),
    "bootloader": (S.BOOT_MENU, "neutral-dark", "Boot Loader"),
    "disks": (S.DISKS, "neutral-mid", "Disks"),
    "gparted": (S.PARTITION, "neutral-mid", "Partition Editor"),
    "disk-usage-analyzer": (T.DISK_USAGE, "blue", "Disk Usage"),
    "usb-creator": (S.USB_STICK, "neutral-mid", "USB Writer"),
    "simple-scan": (S.SCANNER, "blue", "Scanner"),
    "psensor": (S.THERMOMETER, "coral", "Sensors"),
    "keyboard": (S.KEYBOARD, "neutral-mid", "Keyboard"),
    "beonux-machines": (S.VIRTUAL_MACHINE, "violet", "Virtual Machines"),
    "timeshift": (T.RESTORE, "amber", "System Restore"),
    "gnome-power-statistics": (T.POWER_STATS, "amber", "Power Statistics"),
    "redshift": (S.NIGHT_LIGHT, "amber", "Night Light"),
    "dconf-editor": (S.TREE, "violet", "Settings Editor"),
    "desktop-tweaks": (S.SLIDERS, "magenta", "Tweaks"),
    "beonux-welcome": (B.WELCOME, "amber", "Welcome"),
    # The bare tile. An app with its own mark wears that mark, unchanged, on this.
    "beonux-plate": (drawn(), "neutral-light", "Plate"),
    "beonux-ai": (K.SPARKLE, "purple", "Beonux AI"),
    "beonux-qr-codes": (K.QR, "neutral-dark", "QR Codes"),
    "beonux-extensions": (B.SYSEXT, "violet", "System Extensions"),
    "beonux-firmware": (B.FIRMWARE, "teal", "Firmware"),
    "beonux-containers": (B.CONTAINERS, "blue", "Containers"),
    "beonux-recovery": (B.RECOVERY, "coral", "Recovery and Reset"),
    "beonux-install": (B.INSTALL, "blue", "Install Beonux"),
}

# Settings panes: name -> (glyph, hue, title), hue by meaning. Neighbours in
# the Settings sidebar differ in hue. palette.badge() deepens the light hues
# (amber, lime, teal, green) until the white glyph holds 3:1.
_BADGES = {
    "preferences-system-network": (G.SYM["network-wired"], "teal", "Network"),
    "preferences-system-bluetooth": (G.SYM["bluetooth"], "blue", "Bluetooth"),
    "preferences-system-bluetooth-inactive": (S.BLUETOOTH_OFF, "blue", "Bluetooth Off"),
    "preferences-desktop-display": (S.DISPLAY, "purple", "Display"),
    "preferences-system-sound": (G.SYM["audio-volume"], "magenta", "Sound"),
    "preferences-system-power": (G.SYM["battery"], "green", "Power"),
    "preferences-system-windows": (S.WINDOWS, "blue", "Windows"),
    "workspace-overview": (S.WORKSPACES, "violet", "Workspaces"),
    "preferences-system-hotcorners": (S.HOT_CORNERS, "purple", "Hot Corners"),
    "preferences-desktop-theme": (G.SYM["appearance"], "neutral-dark", "Appearance"),
    "preferences-desktop-wallpaper": (S.WALLPAPER, "magenta", "Background"),
    "preferences-desktop-screensaver": (S.SCREENSAVER, "purple", "Screensaver"),
    "preferences-system-brightness-lock": (S.LOCK_SCREEN, "violet", "Screen Lock"),
    "preferences-system-notifications": (G.SYM["notification"], "coral", "Notifications"),
    "preferences-system-search": (G.SYM["search"], "blue", "Search"),
    "preferences-desktop-online-accounts": (S.ONLINE_ACCOUNTS, "teal", "Online Accounts"),
    "preferences-system-sharing": (S.SHARING, "amber", "Sharing"),
    "preferences-desktop-peripherals": (S.MOUSE, "neutral-mid", "Mouse and Touchpad"),
    "preferences-desktop-keyboard": (S.KEYBOARD, "neutral-mid", "Keyboard"),
    "preferences-desktop-keyboard-shortcuts": (S.SHORTCUTS, "violet", "Shortcuts"),
    "preferences-color": (S.COLOUR_MIX, "magenta", "Colour"),
    "preferences-desktop-font": (T.FONT, "blue", "Fonts"),
    "preferences-desktop-accessibility": (S.ACCESSIBILITY, "blue", "Accessibility"),
    "preferences-system-privacy": (S.PRIVACY, "green", "Privacy"),
    "preferences-system-login": (S.LOGIN, "violet", "Login"),
    "preferences-desktop-user": (S.USER, "coral", "User"),
    "system-users": (S.USERS, "coral", "Users"),
    "locale": (S.LOCALE, "lime", "Language and Region"),
    "preferences-system-time": (T.CLOCK, "amber", "Date and Time"),
    "session-properties": (S.SESSION, "coral", "Startup Apps"),
    "software-properties": (S.SERVERS, "violet", "Software Sources"),
    "preferences-plugins": (S.PLUG, "coral", "Plugins"),
    "preferences-web-browser-cookies": (S.COOKIE, "magenta", "Cookies"),
    "preferences-web-browser-stylesheets": (S.STYLESHEET, "violet", "Stylesheets"),
    "preferences-other": (C.OTHER, "neutral-light", "Other Settings"),
}

# Menu categories take the hue of their meaning (ceramic: they open a menu).
_CATEGORIES = {
    "applications-accessories": (C.ACCESSORIES, "teal", "Accessories"),
    "applications-utilities": (C.UTILITIES, "neutral-dark", "Utilities"),
    "applications-education": (C.EDUCATION, "lime", "Education"),
    "applications-engineering": (C.ENGINEERING, "lime", "Engineering"),
    "applications-games": (GA.GAMEPAD, "coral", "Games"),
    "applications-puzzles": (GA.JIGSAW, "coral", "Puzzles"),
    "applications-graphics": (C.GRAPHICS, "magenta", "Graphics"),
    "applications-mathematics": (C.MATHS, "lime", "Mathematics"),
    "applications-science": (C.SCIENCE, "lime", "Science"),
    "applications-multimedia": (C.MULTIMEDIA, "purple", "Multimedia"),
    "applications-office": (C.OFFICE, "blue", "Office"),
    "applications-other": (C.OTHER, "neutral-mid", "Other"),
    "applications-system": (C.SYSTEM, "neutral-dark", "System"),
}
_CATEGORY_BADGES = {
    "preferences-desktop-default-applications": (S.DEFAULT_APPS, "coral", "Default Apps"),
}

# Aliases, one canonical per line: "canonical: alias alias ...". A canonical
# may be "context/name" for a drawing that lives in another context.
_APP_ALIASES = """
beonux-qr-codes: dev.duxlabs.shell.qr
helix: com.helix_editor.Helix org.beonux.Editor
yazi: org.gnome.Nautilus org.beonux.Files
beonux-security: org.beonux.Security
beonux-power: org.beonux.PowerMode
beonux-hardware: org.beonux.Hardware
beonux-dotfiles: org.beonux.Dotfiles
kitty: org.beonux.Terminal utilities-terminal Etermutilities-terminal Terminal bash br.app.pw3270.terminal com.gexperts.Tilix deepin-terminal gnome-eterm gnome-terminal gnome-xterm io.github.tofudd.lanchat.terminal konsole lxterminal openterm org.gnome.Ptyxis org.gnome.Terminal org.xfce.terminal org.xfce.terminal-settings org.xfce.terminalemulator qterminal terminal-tango terra tilda velocitty xfce-terminal guake yakuake org.kde.yakuake terminator terminix terminology sakura xterm xterm-color xterm-color_32x32 xterm-color_48x48 xterm_32x32 xterm_48x48 finalterm final-term gksu-root-terminal byobu
beonux-apps: org.beonux.Apps app-launcher gnome-panel-launcher org.xfce.panel.launcher gnome-do synapse ulauncher
beonux-updates: org.beonux.Updates system-software-update software-update-available software-update-urgent aptdaemon-update-cache aptdaemon-upgrade aptkit-update-cache aptkit-upgrade pamac-updater update-manager zen-icon zen-icon.svg update-notifier
beonux-ctl: dev.duxlabs.shell.settings org.beonux.Settings preferences-system configuration_section gtk-preferences org.xfce.settings.editor system-settings preferences-management-service
beonux-machines: boxes gnome-boxes org.gnome.Boxes virtman virt-manager
beonux-firmware: org.gnome.Firmware
beonux-containers: distrobox
accessories-calculator: calc com.expidusos.calculator galculator gcbalculator gnome-calculator io.github.alexkdeveloper.calculator io.liri.Calculator kcalc org.gnome.Calculator speedcrunch preferences-kcalc-constants
accessories-camera: kamoso cheese org.gnome.Cheese
accessories-character-map: gnome-character-map gucharmap kcharselect
accessories-clipboard: beonux-clipboard clipit klipper copyq com.github.hluk.copyq glippy
accessories-dictionary: dictionary flegita goldendict org.gnome.Dictionary org.xfce.Dictionary stardict xfce4-dict accessories-thesaurus kthesaurus
accessories-document-viewer: org.gnome.Papers beonux-document-viewer atril gnome-pdf graphics-viewer-document qpdfview xpdf xreader evince org.gnome.Evince okular org.kde.okular gnome-documents org.gnome.Documents
accessories-media-converter: converseen convertall ffmulticonverter oggconvert soundconverter soundconverter-logo soundkonverter gnac transmageddon
accessories-painting: com.github.PintaProject.Pinta gnome-paint gp gpaint kolourpaint mtpaint mypaint org.mypaint.MyPaint org.tuxpaint.Tuxpaint pinta tuxpaint com.github.maoschanz.drawing
accessories-podcast: gpodder org.gpodder.gpodder
accessories-system-cleaner: computerjanitor gconf-cleaner bleachbit org.bleachbit.BleachBit sweeper
accessories-text-editor: Sci48M gedit gedit-icon gedit-logo juffed kate kedit medit text-editor leafpad
addressbook: gnome-contacts kaddressbook kontact ktp-contacts org.gnome.Contacts
archive-manager: 7z 7zip archive-mounter archivemanager ark engrampa file-roller org.gnome.ArchiveManager org.gnome.FileRoller p7zip unfold utilities-file-archiver xarchiver
calendar: clockenstein-calendar date dayfolder gnome-calendar korganizer maya office-calendar orage org.gnome.Calendar osmo preferences-calendar-and-tasks xfcalendar ximian-evolution-calendar
clock: alarm-clock cuckoo org.xfce.panel.clock gnome-clocks clockenstein-clocks gworldclock org.gnome.clocks
gnome-break-timer: com.github.vikdevelop.timer
hamster: org.gnome.Hamster hamster-time-tracker ktimetracker
gnome-weather: com.github.bitseater.weather io.github.amit9838.weather my-weather-indicator org.gnome.Weather org.gnome.Weather.Application stormcloud io.github.archisman_panigrahi.typhoon typhoon
notes: dev.duxlabs.shell.notepad basket bijiben com.github.alexkdeveloper.notepad gnome-sticky-notes-applet gnote io.github.nuttyartist.notes knotes org.gnome.Gnote org.gnome.Notes sticky tomboy xfce4-notes-plugin
gnome-todo: org.gnome.Todo gtg org.gnome.GTG agenda com.github.dahenson.agenda
gcolor2: dev.duxlabs.shell.colorpicker gpick agave kcolorchooser
screenruler: screenruler-icon
gnome-screenshot: applets-screenshooter ksnapshot org.gnome.Screenshot org.xfce.screenshooter
gtk-recordmydesktop: beonux-screen-recorder kazam eidete simplescreenrecorder
desktop-magnifier: kmag
onboard: cinnamon-virtual-keyboard
font-viewer: fonts kfontview org.gnome.font-viewer
gnome-books: org.gnome.Books xepub
maps: gnome-maps org.gnome.Maps
earth: marble
system-help: chmsee-icon gnome-help gnuchm kchmviewer khelpcenter susehelpcenter xchm help-browser
internet-web-browser: browser epiphany epiphany-browser epiphany-icon epiphany-webkit org.gnome.Epiphany org.xfce.webbrowser redhat-web-browser web-browser webbrowser-app
internet-mail: claws-mail email evolution kmail mail-generic mail_generic org.xfce.mailreader redhat-email sylpheed unity-mail xfce-mail
internet-news-reader: akregator liferea pan
internet-telephony: linphone modem-manager-gui
remote-desktop: gnome-remote-desktop krdc krfb org.kde.krdc org.remmina.Remmina preferences-desktop-remote-desktop remmina
transmission: com.transmissionbt.Transmission transgui transmission-gtk ktorrent org.kde.ktorrent qbittorrent
blueman: blueradio blueradio-48 bluetooth-48 bluetooth-radio bluetoothradio bt-logo
deja-dup: luckybackup
multimedia-audio-player: beonux-music-player decibel gnome-music kscd org.gnome.Music sonata rhythmbox org.gnome.Rhythmbox org.gnome.Rhythmbox3
multimedia-video-player: beonux-video-player audience bino dragonplayer totem org.gnome.Totem xplayer parole org.xfce.parole kaffeine
multimedia-photo-viewer: beonux-image-viewer eog eom geeqie gpicview gwenview lximage lximage-qt mirage multimedia-photo-manager org.xfce.ristretto ristretto showfoto showphoto xviewer gthumb org.gnome.gThumb viewnior pix org.kde.pix
gnome-photos: com.endlessm.photos org.gnome.Photos shotwell org.gnome.Shotwell
video-editor: avidemux kdenlive org.avidemux.Avidemux org.kde.kdenlive
audio-equalizer: audio-equaliser equaliser equalizer pulseaudio-equalizer easyeffects com.github.wwmm.easyeffects
gnome-sound-recorder: audio-recorder com.github.alexkdeveloper.recorder org.gnome.SoundRecorder sound-recorder
disk-burner: GnomeBaker asounder asunder audex gnome-baker k3b ripperx brasero org.gnome.Brasero xfburn org.xfce.xfburn stock_xfburn
gitg: giteye org.gnome.gitg
meld: org.gnome.meld
ghex: org.gnome.GHex okteta org.kde.okteta wxHexEditor org.wxhexeditor.wxHexEditor
devhelp: org.gnome.Devhelp
passwords: gnome-encfs-manager org.gnome.seahorse.Application password preferences-desktop-user-password revelation seahorse seahorse-preferences
gnupg: gcr-gnupg kgpg kleopatra
firewall: firestarter firewall-config gufw gufw_menu preferences-system-firewall system-config-firewall
system-software-install: gnome-software org.gnome.Software appgrid aptdaemon-download aptdaemon-working aptkit-download aptkit-working lubuntu-software-center software-center softwarecenter system-software-installer
system-software-package-manager: aptik aptik-gtk dnfdragora gnome-apt gnome-mime-application-x-deb pamac pamac-manager synaptic yumex
catfish: org.xfce.catfish recoll searchmonkey tracker org.xfce.appfinder xfce4-appfinder
extensions: 67EF_addoninstaller.0 gnome-shell-extension-prefs org.gnome.Extensions
utilities-system-monitor: dev.duxlabs.shell.sysmon gkrellm gnome-monitor gnome-system-monitor htop ksysguard org.gnome.SystemMonitor org.xfce.taskmanager preferences-system-performance ro.fxdata.taskmonitor.viewer
logviewer: gnome-logs gpk-log logview mate-system-log org.gnome.Logs system-utilities-logviewer utilities-log-viewer
system-error: abrt apport apport-gtk2 bug-buddy gnome-abrt kbugbuster
bootloader: boot-repair bum grub-customizer
disks: gnome-device-manager gnome-disks org.gnome.DiskUtility palimpsest
gparted: partitionmanager
disk-usage-analyzer: baobab filelight mate-disk-usage-analyzer org.gnome.baobab
usb-creator: org.xfce.volman unetbootin usb-creator-gtk usb-creator-kde
simple-scan: org.gnome.SimpleScan
psensor: Psensor_normal xfce-4-sensors
gnome-power-statistics: mate-power-statistics org.gnome.PowerStats
redshift: fluxgui
dconf-editor: ca.desrt.dconf-editor gconf-editor
desktop-tweaks: org.xfce.xfwm4-tweaks wmtweaks gnome-tweak-tool org.gnome.tweaks unity-tweak-tool
session-properties: cinnamon-session-properties cs-startup-programs gnome-session gnome-session-properties mate-session-properties mdmflexiserver org.xfce.session preferences-system-session preferences-system-session-services system-config-services xfce4-session
software-properties: cs-sources gpk-prefs
system-users: config-users cs-user-accounts system-config-users xfsm-switch-user
locale: config-language cs-language cs-region preferences-desktop-locale ibus ibus-engine ibus-setup ibus-bopomofo ibus-pinyin im-chooser cs-input-method
workspace-overview: cs-workspaces gnome-panel-workspace-switcher mate-panel-workspace-switcher org.xfce.panel.pager org.xfce.workspaces workspace-switcher xfce4-workspaces
preferences-system-bluetooth: preferences-bluetooth
preferences-color: application-vnd.iccprofile cinnamon-preferences-color gnome-color-manager mate-color-manager org.xfce.settings.color preferences-desktop-color unity-color-panel
preferences-desktop-accessibility: access accessibility accessibility-directory accessibility_section ax-applet cs-universal-access gnome-settings-accessibility-technologies orca org.xfce.settings.accessibility
preferences-desktop-display: cinnamon-preferences-desktop-display gnome-display-properties mate-preferences-desktop-display org.xfce.settings.display unity-display-panel
preferences-desktop-font: gnome-settings-font
preferences-desktop-keyboard: cs-keyboard eekboard org.xfce.settings.keyboard
preferences-desktop-keyboard-shortcuts: gnome-settings-keybindings key_bindings
preferences-desktop-online-accounts: credentials-preferences cs-online-accounts gnome-online-accounts-gtk goa-panel
preferences-desktop-peripherals: org.xfce.settings.mouse
preferences-desktop-screensaver: cs-screensaver kscreensaver org.xfce.ScreenSaver screensaver xscreensaver
preferences-desktop-theme: cs-themes gnome-settings-theme gtk-theme-config org.xfce.settings.appearance preferences-theme style
preferences-desktop-user: avatar-default cs-user goa-account kuser mugshot user_icon user-info userinfo preferences-desktop-personal
preferences-desktop-wallpaper: background gnome-settings-background wallpaper xfce4-backdrop
preferences-plugins: preferences-plugin
preferences-system-hotcorners: brightside cs-overview
preferences-system-login: cs-login gdm gdm-setup gdm-xnest lightdm-settings login mdmsetup system-config-authentication user_auth
preferences-system-network: knetattach mate-network-properties networkmanager
preferences-system-notifications: cs-notifications gnome-panel-notification-area mate-notification-properties org.xfce.notification preferences-desktop-notification preferences-desktop-notification-bell preferences-desktop-notifications xfce4-notifyd
preferences-system-power: cs-power gnome-power-manager mate-power-manager org.xfce.powermanager preferences-system-power-management unity-power-panel xfpm-ac-adapter
preferences-system-privacy: activity-log-manager cs-privacy
preferences-system-sharing: preferences-system-network-sharing
preferences-system-sound: arts cs-sound gnome-mixer gnome-settings-sound gstreamer-properties kcmsound kmix knotify multimedia multimedia-volume-control preferences-desktop-sound sound unity-sound-panel volume-knob xfce4-mixer xfce4-sound gnome-volume-control
preferences-system-time: cinnamon-preferences-system-time gnome-panel-clock mate-panel-clock orage_globaltime system-config-date time-admin unity-datetime-panel
preferences-system-windows: cs-windows gnome-panel-window-list gnome-panel-window-menu gnome-window-manager kcmkwm kwin org.xfce.panel.tasklist org.xfce.panel.windowmenu org.xfce.xfwm4 preferences-system-windows-actions xfwm4
"""

# Categories that are the same drawing as an app answer from the apps
# context; Cinnamon panes point at the beonux pane that means the same.
_CATEGORY_ALIASES = """
applications-accessories: gnome-util redhat-accessories
applications-utilities: package_utilities xfce-utils
apps/helix: applications-development gnome-devel package_development redhat-programming xfce-devel applications-haskell applications-java applications-monodevelopment applications-ocaml applications-php applications-python applications-ruby
apps/beonux-hardware: applications-electronics cs-cat-hardware cs-drivers cs-details
apps/font-viewer: applications-font
apps/internet-web-browser: applications-internet gnome-globe package_network redhat-internet stock_internet xfce-internet
apps/beonux-ctl: preferences-desktop gnome-control-center gnome-settings kcontrol org.xfce.settings.manager redhat-preferences xfce4-settings cs-general cs-cat-prefs
apps/desktop-tweaks: preferences-desktop-tweaks cs-desktop-effects
applications-education: applications-education-school
applications-games: gnome-joystick package_games redhat-games xfce-games
applications-graphics: gnome-graphics package_graphics redhat-graphics xfce-graphics
applications-multimedia: gnome-multimedia multimedia_section package_multimedia redhat-sound_video xfce-multimedia preferences-desktop-multimedia
applications-office: gnome-applications package_office redhat-office xfce-office
applications-other: gnome-other
applications-system: gnome-system package_system redhat-system_tools cs-cat-admin
preferences-desktop-default-applications: cs-default-applications gnome-settings-default-applications org.xfce.settings.default-applications org.xfce.settings.preferred-applications
apps/preferences-desktop-wallpaper: cs-backgrounds
apps/preferences-system-bluetooth: cs-bluetooth
apps/preferences-desktop-theme: cs-cat-appearance
apps/preferences-color: cs-color
apps/preferences-system-time: cs-date-time
apps/preferences-desktop-display: cs-display
apps/preferences-plugins: cs-extensions
apps/firewall: cs-firewall
apps/preferences-desktop-font: cs-fonts
apps/preferences-desktop-peripherals: cs-mouse cs-gestures
apps/preferences-system-network: cs-network
apps/redshift: cs-nightlight
apps/preferences-system-windows: cs-tiling
devices/printer: cs-printer
devices/input-tablet: cs-tablet
"""


def _aliases(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for row in filter(None, text.splitlines()):
        name, _, names = row.partition(": ")
        out.update(dict.fromkeys(names.split(), name))
    return out


def _build() -> dict[str, dict[str, Icon]]:
    apps = {n: ceramic(gl, hue, t) for n, (gl, hue, t) in _APPS.items()}
    apps |= {n: badge(gl, hue, t) for n, (gl, hue, t) in _BADGES.items()}
    cats = {n: ceramic(gl, hue, t) for n, (gl, hue, t) in _CATEGORIES.items()}
    cats |= {n: badge(gl, hue, t) for n, (gl, hue, t) in _CATEGORY_BADGES.items()}
    return {"apps": apps, "categories": cats}


ENTRIES: dict[str, dict[str, Icon]] = _build()
ALIASES: dict[str, dict[str, str]] = {
    "apps": _aliases(_APP_ALIASES),
    "categories": _aliases(_CATEGORY_ALIASES),
}
