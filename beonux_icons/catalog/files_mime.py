"""Mimetypes: porcelain documents whose fold and foot band carry the family hue.

Families by hue: documents blue, code violet, configuration neutral-mid,
images magenta, audio and video purple, archives and packages amber,
programs and system files neutral-dark, disks and raw data neutral-mid,
transfer teal, trust green. Within a family a type differs by its mark,
never by a label; a type with no mark of its own is an alias.
"""

from ..glyphs import core as G
from ..glyphs import devices as D
from ..glyphs import mimetypes as M
from ..glyphs import mimetypes_code as C
from ..glyphs import mimetypes_media as X
from ..glyphs import mimetypes_system as S
from ..glyphs import places as P
from .spec import Icon, document


def flip(groups: dict[str, str]) -> dict[str, str]:
    """``{target: "alias alias ..."}`` -> ``{alias: target}``."""
    return {alias: target for target, names in groups.items() for alias in names.split()}


def _doc(glyph, hue: str, title: str, **kw) -> Icon:
    return document(glyph, hue, title, **kw)


_TEXT = {
    "text-x-generic": _doc(M.TEXT, "blue", "Text", rtl=True),
    "text-x-generic-template": _doc(M.template(M.TEXT), "blue", "Text Template", rtl=True),
    "text-x-preview": _doc(M.PREVIEW, "neutral-mid", "Empty Document"),
    "text-x-readme": _doc(M.README, "blue", "Read Me"),
    "text-x-authors": _doc(M.AUTHORS, "blue", "Authors"),
    "text-x-copying": _doc(M.COPYING, "blue", "Licence"),
    "text-x-install": _doc(M.INSTALL, "neutral-dark", "Install Notes"),
    "text-x-log": _doc(S.LOG, "neutral-dark", "Log"),
    "text-markdown": _doc(M.MARKDOWN, "violet", "Markdown"),
    "text-x-changelog": _doc(M.CHANGELOG, "violet", "Changelog"),
    "text-x-patch": _doc(M.PATCH, "violet", "Patch"),
    "text-x-gettext-translation": _doc(M.TRANSLATION, "violet", "Translation"),
    "text-x-gettext-translation-template": _doc(M.template(M.TRANSLATION), "violet", "Translation Template"),
}

_OFFICE = {
    "x-office-document": _doc(M.DOCUMENT, "blue", "Document", rtl=True),
    "x-office-document-template": _doc(M.template(M.DOCUMENT), "blue", "Document Template", rtl=True),
    "x-office-spreadsheet": _doc(M.SPREADSHEET, "green", "Spreadsheet"),
    "x-office-spreadsheet-template": _doc(M.template(M.SPREADSHEET), "green", "Spreadsheet Template"),
    "x-office-presentation": _doc(M.PRESENTATION, "coral", "Presentation", rtl=True),
    "x-office-presentation-template": _doc(M.template(M.PRESENTATION), "coral", "Presentation Template", rtl=True),
    "x-office-drawing": _doc(M.DRAWING, "magenta", "Drawing"),
    "x-office-drawing-template": _doc(M.template(M.DRAWING), "magenta", "Drawing Template"),
    "x-office-database": _doc(M.DATABASE, "teal", "Database"),
    "x-office-math": _doc(M.MATH, "lime", "Formula"),
    "x-office-chart": _doc(M.CHART, "lime", "Chart"),
    "x-office-calendar": _doc(M.CALENDAR, "amber", "Calendar"),
    "x-office-address-book": _doc(M.ADDRESS_BOOK, "blue", "Address Book"),
    "office-contact": _doc(M.CONTACT, "blue", "Contact"),
    "application-pdf": _doc(M.PDF, "coral", "PDF Document"),
    "application-epub+zip": _doc(S.EBOOK, "blue", "E-book"),
}

_CODE = {
    "text-x-source": _doc(C.SOURCE, "violet", "Source Code"),
    "text-x-c++src": _doc(C.SOURCE_PLUS, "violet", "C++ Source"),
    "text-x-chdr": _doc(C.HEADER, "violet", "C Header"),
    "text-x-python": _doc(C.INDENT, "violet", "Python Source"),
    "application-x-ruby": _doc(C.RUBY, "violet", "Ruby Source"),
    "text-rust": _doc(S.RUST, "violet", "Rust Source"),
    "text-x-go": _doc(S.GO, "violet", "Go Source"),
    "application-javascript": _doc(S.JAVASCRIPT, "violet", "JavaScript Source"),
    "text-x-typescript": _doc(S.TYPESCRIPT, "violet", "TypeScript Source"),
    "text-x-nix": _doc(S.NIX, "violet", "Nix Expression"),
    "text-x-lua": _doc(S.LUA, "violet", "Lua Source"),
    "application-json": _doc(C.DATA, "violet", "JSON Data"),
    "text-xml": _doc(C.MARKUP, "violet", "Markup"),
    "text-css": _doc(C.STYLE, "violet", "Stylesheet"),
    "text-x-makefile": _doc(C.BUILD, "violet", "Build File"),
    "text-x-tex": _doc(C.TEX, "violet", "TeX Document"),
    "text-x-bibtex": _doc(C.BIBLIOGRAPHY, "violet", "Bibliography"),
    "text-x-script": _doc(G.TERMINAL, "neutral-dark", "Script"),
    "application-toml": _doc(S.CONFIG, "neutral-mid", "Configuration"),
    "text-html": _doc(C.WEB, "blue", "Web Page"),
    "internet-feed": _doc(X.NEWS, "blue", "Feed"),
}

_MEDIA = {
    "image-x-generic": _doc(X.IMAGE, "magenta", "Image"),
    "image-png": _doc(S.CHECKER, "magenta", "PNG Image"),
    "image-x-dcraw": _doc(S.APERTURE, "magenta", "Raw Photo"),
    "image-x-xcf": _doc(X.LAYERS, "magenta", "Layered Image"),
    "model": _doc(X.MODEL, "magenta", "3D Model"),
    "font-x-generic": _doc(X.FONT, "magenta", "Font"),
    "application-x-theme": _doc(X.THEME, "magenta", "Theme"),
    "audio-x-generic": _doc(X.AUDIO, "purple", "Audio"),
    "audio-x-playlist": _doc(X.PLAYLIST, "purple", "Playlist", rtl=True),
    "video-x-generic": _doc(X.VIDEO, "purple", "Video"),
    "text-x-ssa": _doc(C.SUBTITLES, "purple", "Subtitles"),
}

_SYSTEM = {
    "package-x-generic": _doc(X.PACKAGE, "amber", "Package"),
    "application-vnd.flatpak.ref": _doc(S.PACKAGE_INSTALL, "amber", "Install Reference"),
    "application-x-archive": _doc(X.ARCHIVE, "amber", "Archive"),
    "application-zip": _doc(S.ZIP, "amber", "Zip Archive"),
    "application-x-tar": _doc(S.TAR, "amber", "Tar Archive"),
    "application-zstd": _doc(S.COMPRESSED, "amber", "Compressed File"),
    "application-x-java-archive": _doc(X.JAR, "amber", "Java Archive"),
    "application-x-partial-download": _doc(X.PARTIAL, "teal", "Partial Download"),
    "application-x-bittorrent": _doc(X.SWARM, "teal", "Torrent"),
    "application-certificate": _doc(X.CERTIFICATE, "green", "Certificate"),
    "application-pgp": _doc(G.SYM["lock"], "green", "Encrypted"),
    "application-x-pem-key": _doc(X.KEY, "green", "Key"),
    "application-x-cd-image": _doc(X.DISK_IMAGE, "neutral-mid", "Disc Image"),
    "application-x-raw-disk-image": _doc(D.DRIVE_HARDDISK, "neutral-mid", "Disk Image"),
    "application-x-efi": _doc(S.EFI, "neutral-mid", "Firmware"),
    "application-x-trash": _doc(P.TRASH, "neutral-mid", "Backup File"),
    "application-x-executable": _doc(S.EXECUTABLE, "neutral-dark", "Program"),
    "application-x-sharedlib": _doc(S.SHAREDLIB, "neutral-dark", "Shared Library"),
    "application-x-appimage": _doc(S.APPIMAGE, "neutral-dark", "Portable App"),
    "application-x-desktop": _doc(X.LAUNCHER, "neutral-dark", "Launcher"),
    "application-octet-stream": _doc(X.BINARY, "neutral-mid", "Binary"),
    "unknown": _doc(X.UNKNOWN, "neutral-mid", "Unknown"),
}

MIMETYPES = {**_TEXT, **_OFFICE, **_CODE, **_MEDIA, **_SYSTEM}

_DOC_ALIASES = {
    "text-x-generic": "text-plain text document wordprocessing text-x-nfo",
    "text-x-log": "text-x-syslog application-x-log",
    "text-x-preview": "empty application-x-zerosize application-vnd.cups-pdf-banner",
    "text-x-authors": "authors text-x-credits",
    "text-x-copying": "text-x-license",
    "text-x-readme": "text-x-readme-markdown",
    "text-markdown": "text-x-markdown text-x-rst text-x-org",
    "x-office-document": (
        "application-rtf text-enriched text-richtext application-msword application-vnd.ms-word "
        "application-vnd.wordperfect application-vnd.oasis.opendocument.text application-vnd.sun.xml.writer "
        "application-vnd.openxmlformats-officedocument.wordprocessingml.document application-x-abiword"
    ),
    "x-office-document-template": (
        "application-vnd.oasis.opendocument.text-template application-vnd.sun.xml.writer.template "
        "application-vnd.openxmlformats-officedocument.wordprocessingml.template"
    ),
    "x-office-spreadsheet": (
        "application-vnd.ms-excel application-vnd.oasis.opendocument.spreadsheet application-vnd.sun.xml.calc "
        "application-x-gnumeric text-csv text-spreadsheet office-spreadsheet "
        "application-vnd.openxmlformats-officedocument.spreadsheetml.sheet text-tab-separated-values"
    ),
    "x-office-spreadsheet-template": (
        "application-vnd.oasis.opendocument.spreadsheet-template application-vnd.sun.xml.calc.template"
    ),
    "x-office-presentation": (
        "application-vnd.ms-powerpoint application-vnd.ms-powerpoint.presentation.macroEnabled.12 "
        "application-vnd.oasis.opendocument.presentation application-vnd.sun.xml.impress "
        "application-vnd.openxmlformats-officedocument.presentationml.presentation "
        "application-vnd.openxmlformats-officedocument.presentationml.slideshow"
    ),
    "x-office-presentation-template": (
        "application-vnd.oasis.opendocument.presentation-template application-vnd.sun.xml.impress.template"
    ),
    "x-office-drawing": (
        "application-vnd.oasis.opendocument.drawing application-vnd.oasis.opendocument.graphics "
        "application-vnd.sun.xml.draw image-x-svg+xml image-svg+xml image-svg+xml-compressed office-illustration "
        "application-illustrator application-postscript image-x-eps"
    ),
    "x-office-drawing-template": (
        "application-vnd.oasis.opendocument.graphics-template application-vnd.sun.xml.draw.template"
    ),
    "x-office-database": (
        "application-vnd.ms-access application-vnd.oasis.opendocument.database application-sql text-x-sql "
        "application-x-sqlite2 application-x-sqlite3 application-vnd.sqlite3 application-x-gcstar"
    ),
    "x-office-math": "application-vnd.oasis.opendocument.formula application-vnd.sun.xml.math application-mathml+xml",
    "x-office-chart": "application-vnd.oasis.opendocument.chart",
    "x-office-calendar": "vcalendar text-calendar text-x-vcalendar application-ics",
    "office-contact": "vcard text-directory text-vcard text-x-vcard",
    "application-pdf": "application-x-pdf image-vnd.djvu application-oxps application-vnd.ms-xpsdocument",
    "application-epub+zip": "application-x-mobipocket-ebook application-x-fictionbook+xml application-vnd.amazon.ebook",
}

_CODE_ALIASES = {
    "text-x-source": (
        "text-x-csrc text-x-c text-x-vala text-x-csharp text-x-java text-x-java-source text-x-kotlin "
        "text-x-swift text-x-scala text-x-haskell text-x-perl text-x-dart text-x-objcsrc text-x-fortran "
        "text-x-pascal text-x-erlang text-x-elixir text-x-ocaml text-x-zig text-x-nim text-x-d application-x-php "
        "application-x-java application-x-class-file"
    ),
    "text-x-c++src": "text-x-c++ text-x-cpp",
    "text-x-chdr": "text-x-c++hdr text-x-hpp",
    "text-x-python": "text-x-python3 application-x-python",
    "application-x-ruby": "text-x-ruby",
    "text-rust": "text-x-rust application-x-rust",
    "text-x-go": "text-go application-x-go",
    "application-javascript": (
        "application-x-javascript text-javascript text-x-javascript application-ecmascript text-jsx"
    ),
    "text-x-typescript": "application-typescript application-x-typescript text-typescript text-tsx",
    "text-x-nix": "application-x-nix",
    "text-x-lua": "application-x-lua text-lua",
    "text-xml": "application-xml application-xslt+xml application-xhtml+xml",
    "text-css": "text-x-sass text-x-scss text-x-less",
    "text-x-makefile": "text-x-cmake text-x-meson application-x-ninja text-x-dockerfile",
    "text-x-script": (
        "application-x-shellscript shellscript text-x-shellscript application-x-m4 text-x-sh application-x-perl "
        "application-x-csh application-x-zsh application-x-fish text-x-batch application-x-powershell"
    ),
    "application-toml": (
        "text-x-toml application-x-toml application-x-yaml application-yaml text-x-yaml text-yaml text-x-ini "
        "text-x-kdl text-x-conf text-x-config application-x-config text-x-systemd-unit text-x-dbus-service"
    ),
    "text-html": "html text-htmlh www application-vnd.oasis.opendocument.text-web application-x-mswinurl",
    "internet-feed": "application-atom+xml application-rss+xml",
}

_MEDIA_ALIASES = {
    "image-x-generic": (
        "image image-jpeg image-pjpeg image-gif image-webp image-avif image-heif image-heic image-bmp image-tiff "
        "image-x-icon image-vnd.microsoft.icon image-jxl image-jpeg2000"
    ),
    "image-png": "image-x-png image-apng",
    "image-x-dcraw": (
        "image-x-adobe-dng image-dng image-x-canon-cr2 image-x-canon-cr3 image-x-nikon-nef image-x-sony-arw "
        "image-x-fuji-raf image-x-panasonic-rw2 image-x-olympus-orf image-x-pentax-pef"
    ),
    "image-x-xcf": "image-x-compressed-xcf image-vnd.adobe.photoshop image-openraster image-x-krita",
    "model": "application-x-blender image-x-3ds model-gltf+json model-stl model-obj",
    "font-x-generic": "font-ttf font-otf font-woff font-woff2 font-collection application-x-font-ttf",
    "application-x-theme": "application-x-gnome-theme-package",
    "audio-x-generic": (
        "audio-mpeg audio-mp3 audio-x-mp3 audio-x-wav audio-wav audio-vnd.wave audio-flac audio-x-flac audio-ogg "
        "audio-x-vorbis+ogg audio-opus audio-x-opus+ogg audio-aac audio-mp4 audio-x-m4a audio-midi"
    ),
    "audio-x-playlist": "audio-x-mp3-playlist audio-x-mpegurl audio-x-scpls application-vnd.apple.mpegurl",
    "video-x-generic": (
        "media-video application-vnd.rn-realmedia application-x-matroska video-mp4 video-webm video-x-matroska "
        "video-matroska video-quicktime video-x-msvideo video-mpeg video-ogg application-x-flash-video "
        "application-x-shockwave-flash video-x-flv"
    ),
    "text-x-ssa": "application-x-subrip text-vtt text-x-microdvd",
}

_SYSTEM_ALIASES = {
    "package-x-generic": (
        "package application-vnd.debian.binary-package application-x-deb application-x-rpm application-vnd.flatpak "
        "application-vnd.flatpak.repo application-vnd.snap application-x-msi "
        "application-vnd.android.package-archive application-x-xpinstall"
    ),
    "application-vnd.flatpak.ref": "application-x-flatpak-ref",
    "application-x-archive": "application-x-ar application-x-cpio",
    "application-zip": (
        "application-x-zip application-x-zip-compressed application-x-7z-compressed application-x-rar "
        "application-vnd.rar"
    ),
    "application-x-tar": "application-x-gtar",
    "application-zstd": (
        "application-x-zstd application-x-compressed-tar application-x-bzip application-x-bzip2 "
        "application-x-bzip-compressed-tar application-gzip application-x-gzip application-x-xz "
        "application-x-xz-compressed-tar application-x-zstd-compressed-tar application-x-lzma application-x-lz4"
    ),
    "application-x-java-archive": "application-java-archive",
    "application-certificate": (
        "application-pgp-signature application-x-pkcs12 application-x-x509-ca-cert application-pkix-cert"
    ),
    "application-pgp": "application-pgp-encrypted application-x-gpg",
    "application-x-pem-key": "application-pgp-keys application-x-ssh-key",
    "application-x-cd-image": "application-x-iso9660-image application-vnd.efi.iso",
    "application-x-raw-disk-image": (
        "application-x-qemu-disk application-x-apple-diskimage application-x-vmdk-disk "
        "application-x-virtualbox-vdi application-vnd.efi.img"
    ),
    "application-x-efi": "application-x-firmware application-efi",
    "application-x-executable": (
        "binary exec application-x-object application-x-python-bytecode application-x-ms-dos-executable "
        "application-x-msdownload application-x-pie-executable"
    ),
    "application-x-sharedlib": "application-x-sharedobject application-x-sharedlib-static",
    "application-x-appimage": "application-vnd.appimage",
    "application-x-desktop": "application-x-desktop-entry",
}

MIME_ALIASES = flip({**_DOC_ALIASES, **_CODE_ALIASES, **_MEDIA_ALIASES, **_SYSTEM_ALIASES})
