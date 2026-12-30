"""The review document's generator (tools/review.py, docs/review/)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools import review, review_art

ROOT = Path(__file__).resolve().parents[1]
SYMBOL = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke="currentColor">'
    "<style>svg{color:#458102}@media (prefers-color-scheme:dark){svg{color:#86C23F}}</style>"
    '<title>Academic</title><path d="M2 2L22 22"/></svg>'
)


class Ink(unittest.TestCase):
    def test_inked_sets_the_surface_ink_and_drops_the_style_sheet(self) -> None:
        out = review_art.inked(SYMBOL, "#2A2320")
        self.assertNotIn("currentColor", out)
        self.assertNotIn("<style>", out)
        self.assertNotIn("<title>", out)
        self.assertIn('stroke="#2A2320"', out)
        self.assertIn('d="M2 2L22 22"', out)  # the drawing itself is untouched

    def test_solid_fills_a_brand_file_whose_colour_is_a_style_sheet(self) -> None:
        favicon = (ROOT / "brand" / "logo" / "favicon.svg").read_text(encoding="utf-8")
        out = review_art.solid(favicon)
        self.assertNotIn("<style>", out)
        self.assertIn('<svg fill="#14131A" ', out)

    def test_solid_leaves_a_plain_brand_file_byte_for_byte(self) -> None:
        symbol = (ROOT / "brand" / "logo" / "beonux-symbol-black.svg").read_text(encoding="utf-8")
        self.assertEqual(review_art.solid(symbol), symbol)


class Tex(unittest.TestCase):
    def test_special_characters_are_escaped(self) -> None:
        self.assertEqual(
            review.tex("R&D 100% #1 a_b {x} ~ ^ \\"),
            r"R\&D 100\% \#1 a\_b \{x\} \textasciitilde{} \textasciicircum{} \textbackslash{}",
        )

    def test_names_pass_unchanged(self) -> None:
        self.assertEqual(review.tex("Åland Islands, Côte d'Ivoire"), "Åland Islands, Côte d'Ivoire")


class Pages(unittest.TestCase):
    def test_marks_are_inked_per_surface_and_paged_by_twelve(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            web = Path(tmp) / "web"
            folder = web / "ssg-themes"
            folder.mkdir(parents=True)
            marks = []
            for i in range(13):
                key = f"m{i}"
                marks.append({"keyword": key, "title": key, "hue": "lime", "meaning": "a mark",
                              "inks": {"light": "#458102", "dark": "#86C23F"}})  # fmt: skip
                for kind in ("symbolic", "favicon"):
                    (folder / f"{key}-{kind}.svg").write_text(SYMBOL, encoding="utf-8")
            (folder / "index.json").write_text(json.dumps(marks), encoding="utf-8")
            art = review_art.Art(Path(tmp) / "out")
            text = review.mark_pages(art, web)
        self.assertEqual(text.count("\\reviewpage{"), 3)  # two of marks, one of inks
        self.assertIn("Theme marks 2 of 2", text)
        self.assertIn('stroke="#458102"', art.jobs["marks/m0-light"])
        self.assertIn('stroke="#86C23F"', art.jobs["marks/m0-dark-16"])

    def test_family_inks_line_styles_and_keeps_flat_as_drawn(self) -> None:
        flat = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="#1CA971" d="M2 2H22"/></svg>'
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for style, svg in (("line", SYMBOL), ("flat", flat)):
                (folder / style / "16").mkdir(parents=True)
                (folder / style / "a.svg").write_text(svg, encoding="utf-8")
                (folder / style / "16" / "a.svg").write_text(svg, encoding="utf-8")
            files = {s: {"24": f"{s}/a.svg", "16": f"{s}/16/a.svg"} for s in ("line", "flat")}
            icon = {"name": "a", "title": "A", "files": files}
            art = review_art.Art(folder / "out")
            for style in ("line", "flat"):
                review.family_cell(art, folder, icon, (style, "dark"))
        self.assertIn('stroke="#F1F0F8"', art.jobs["family/line/a-dark"])
        self.assertIn('stroke="#F1F0F8"', art.jobs["family/line/a-dark-16"])
        self.assertEqual(art.jobs["family/flat/a-dark"], flat)

    def test_data_counts_flags_and_quotes_the_golden_ladder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            web = Path(tmp)
            (web / "flags").mkdir()
            index = [{"code": "fr"}, {"code": "re", "same_as": "fr"}]
            (web / "flags" / "index.json").write_text(json.dumps(index), encoding="utf-8")
            text = review.facts("0.0.2", 1797774506, web)
        self.assertIn("\\reviewversion{0.0.2}", text)
        self.assertIn("\\reviewdate{December 2026}", text)
        self.assertIn("\\newcommand\\flagdrawings{1}", text)
        self.assertIn("\\newcommand\\flagaliases{1}", text)
        self.assertIn("\\newcommand\\flagladder{6.80, 4.20, 2.60, 1.60}", text)
        self.assertIn("\\newcommand\\flagpositions{4.20, 6.80, 8.40, 11.00, 13.60, 15.20, 17.80}", text)


if __name__ == "__main__":
    unittest.main()
