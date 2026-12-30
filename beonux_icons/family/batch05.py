"""Batch 5 of the web family: the meanings the academic site theme asked
for (papers, licences, talks, quotations and performance).

Four are new Symbols (``glyphs.symbols_family``): file, scale and
quote, and gauge, the power-mode dial centred in its square. Microphone
was in the catalogue. Book is already a meaning (batch 3), so it
gains aliases, not a drawing (AGENTS.md rule 7). The solid, duotone and
flat siblings follow batch 1's rules (``family.batch01``,
docs/STYLES.md).
"""

from __future__ import annotations

from ..glyphs import symbols_family as F
from ..glyphs.base import circ, rect
from .batch02 import FILE_TEXT
from .model import Meaning, duo, fill

# --- files and text --------------------------------------------------------------------------
_PAGE, _FLAP = FILE_TEXT.solid.body
FILE = Meaning(
    "file",
    "File",
    "files",
    "actions/file",
    "blue",
    solid=fill(body=(_PAGE, _FLAP)),
    duotone=duo(F.FILE.fill),
    flat=fill(body=_PAGE, detail=_FLAP),
    aliases=("file-blank", "blank-file", "page", "paper", "file-empty"),
)

_HEADS = tuple(circ(c, 16, 2.75) for c in F.QUOTE_X)
_HOOKS = tuple(f"M{c - 1.75} 16C{c - 1.75} 11 {c} 7.75 {c + 3} 5.75" for c in F.QUOTE_X)  # on the heads' left edge
QUOTE = Meaning(
    "quote",
    "Quote",
    "text",
    "actions/quote",
    "violet",
    solid=fill(body=_HEADS, line=_HOOKS),
    duotone=duo(F.QUOTE_COMMAS),
    flat=fill(body=_HEADS[0], soft=_HOOKS[0], detail=_HEADS[1], line=_HOOKS[1]),
    aliases=("quotation", "quote-marks", "blockquote", "citation", "testimonial"),
)

# --- law -----------------------------------------------------------------------------------------
_PANS = ("M3.25 13.75H9.75A3.25 3.25 0 0 1 3.25 13.75Z", "M14.25 13.75H20.75A3.25 3.25 0 0 1 14.25 13.75Z")
_BEAM_SMALL = "M5.5 6.5H18.5"
# 16 px: each pan and its hangers as one filled cone, as a 2-unit hanger pair fills in;
# drawn 1 unit small and stroked, so the apex rounds.
_CONES = ("M5.5 7.5L7 13A1.5 2 0 0 1 4 13Z", "M18.5 7.5L20 13A1.5 2 0 0 1 17 13Z")
SCALE = Meaning(
    "scale",
    "Scale",
    "legal",
    "actions/scale",
    "blue",  # a licence is a document (GLYPH-BRIEF hue map); neutral-mid's deep stop fades on Dusk
    solid=fill(
        body=_PANS,
        line=(*F.SCALE_STAND, F.SCALE_BEAM, *F.SCALE_HANGERS),
        small=fill(body=_CONES, line=(*F.SCALE_STAND, _BEAM_SMALL, *_CONES)),
    ),
    duotone=duo(F.SCALE_PANS, small=duo(F.SCALE_SMALL_PANS)),
    flat=fill(
        body=_PANS,
        soft=(F.SCALE_BEAM, *F.SCALE_HANGERS),
        line=F.SCALE_STAND,
        small=fill(body=_CONES, soft=(_BEAM_SMALL, *_CONES), line=F.SCALE_STAND),
    ),
    aliases=("balance", "scales", "justice", "legal", "law", "licence", "license"),
)

# --- performance and speaking ------------------------------------------------------------------
_DIAL = F.GAUGE_DIAL + "Z"
_NEEDLE = F.GAUGE_NEEDLE
_FACE = "M5.97 18A6.8 6.8 0 1 1 18.03 18Z"  # inside the rim, down to 1 unit below the needle's hub
GAUGE = Meaning(
    "gauge",
    "Gauge",
    "charts",
    "actions/gauge",
    "amber",
    solid=fill(body=_DIAL, line=_DIAL, cut=_NEEDLE),
    duotone=duo("M5.34 17A7 7 0 1 1 18.66 17Z"),
    # flat: the face in the deep stop under a top-stop rim, the needle knocked out of it, so
    # the needle reads at 3:1 on Porcelain and 5.5:1 on Dusk (a deep needle on amber is 1.7:1)
    flat=fill(soft=F.GAUGE_DIAL, detail=_FACE, cut=_NEEDLE),
    aliases=("speedometer", "performance", "speed", "meter", "dial"),
)

_CAPSULE = rect(9, 3, 6, 11, 3)
_CRADLE = ("M6.5 11A5.5 5.5 0 0 0 17.5 11", "M12 16.5V20")
MICROPHONE = Meaning(
    "microphone",
    "Microphone",
    "media",
    "status/microphone",
    "purple",
    solid=fill(body=_CAPSULE, line=_CRADLE),
    duotone=duo(rect(9.5, 3.5, 5, 10, 2.5)),
    flat=fill(body=_CAPSULE, line=_CRADLE),
    aliases=("mic", "talk", "talks", "speaking", "speech", "voice"),
)

BATCH: tuple[Meaning, ...] = (FILE, SCALE, GAUGE, QUOTE, MICROPHONE)
