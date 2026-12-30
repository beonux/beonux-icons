"""scripts/check_svgs.py rejects every way an SVG can run code or fetch a resource.

Each case is a whole SVG; the checker must name at least one problem. The
generated icons must still pass, so the checker cannot simply reject all.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_svgs", ROOT / "scripts" / "check_svgs.py")
check_svgs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_svgs)

SVG = 'xmlns="http://www.w3.org/2000/svg"'
ACTIVE = {
    "script": f"<svg {SVG}><script>alert(1)</script></svg>",
    "prefixed script": f'<svg {SVG} xmlns:s="http://www.w3.org/2000/svg"><s:script>alert(1)</s:script></svg>',
    "event handler": f'<svg {SVG} onload="alert(1)"/>',
    "foreignObject": f"<svg {SVG}><foreignObject/></svg>",
    "bitmap": f'<svg {SVG}><image href="#a"/></svg>',
    "external href": f'<svg {SVG}><use href="http://example.com/x.svg#a"/></svg>',
    "external xlink:href": f'<svg {SVG} xmlns:xlink="http://www.w3.org/1999/xlink"><use xlink:href="x.svg#a"/></svg>',
    "external url()": f'<svg {SVG}><rect fill="url(http://example.com/p#g)"/></svg>',
    "entity that expands to a script": (
        f'<!DOCTYPE svg [<!ENTITY x "&#60;script&#62;alert(1)&#60;/script&#62;">]><svg {SVG}>&x;</svg>'
    ),
    "animation that sets href": (
        f'<svg {SVG}><a><set attributeName="href" to="javascript:alert(1)"/><text>x</text></a></svg>'
    ),
    "style sheet import": f'<svg {SVG}><style>@import "http://example.com/x.css";</style></svg>',
    "html element": f'<svg {SVG}><h:iframe xmlns:h="http://www.w3.org/1999/xhtml"/></svg>',
    "style sheet processing instruction": f'<?xml-stylesheet href="http://example.com/x.css"?><svg {SVG}/>',
    "not well-formed": f"<svg {SVG}><script>",
}


class CheckSvgs(unittest.TestCase):
    def test_every_active_construct_is_found(self):
        for name, svg in ACTIVE.items():
            with self.subTest(case=name):
                self.assertNotEqual(check_svgs.problems(svg), [])

    def test_a_generated_icon_passes(self):
        icon = next((ROOT / "themes" / "beonux" / "scalable" / "apps").glob("beonux-*.svg"))
        self.assertEqual(check_svgs.problems(icon.read_text(encoding="utf-8")), [])

    def test_internal_references_pass(self):
        svg = (
            f'<svg {SVG} xmlns:xlink="http://www.w3.org/1999/xlink"><defs><path id="a" d="M0 0"/></defs>'
            '<use xlink:href="#a" fill="url(#g)"/></svg>'
        )
        self.assertEqual(check_svgs.problems(svg), [])

    def test_the_web_colour_scheme_rule_passes_only_in_web_mode(self):
        rule = "svg{color:#1a1a1a}@media (prefers-color-scheme:dark){svg{color:#f0f0f0}}"
        svg = f'<svg {SVG}><style>{rule}</style><path d="M0 0"/></svg>'
        self.assertEqual(check_svgs.problems(svg, scheme=True), [])
        self.assertEqual(check_svgs.problems(svg), ["style sheet"])

    def test_any_other_style_sheet_fails_in_web_mode(self):
        rules = [
            '@import "http://example.com/x.css";',
            "svg{color:#1a1a1a}@media (prefers-color-scheme:dark){svg{color:#f0f0f0}}"
            "svg{background:url(http://example.com/x.png)}",
            "svg{color:red}",
            "",
        ]
        for rule in rules:
            with self.subTest(rule=rule):
                svg = f"<svg {SVG}><style>{rule}</style></svg>"
                self.assertEqual(check_svgs.problems(svg, scheme=True), ["style sheet"])


if __name__ == "__main__":
    unittest.main()
