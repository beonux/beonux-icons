"""What `make web` and `make review` write, with a stand-in for rsvg-convert and magick."""

from __future__ import annotations

import hashlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from beonux_icons.flags import web as flags_web
from tests.programs import MAGICK, calls, run, stand_in
from tools import review, review_art

IMG = re.compile(r"\\img\{([^}]+)\}")


class Exported(unittest.TestCase):
    """The web subset, exported once."""

    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.folder = Path(folder.name)
        cls.web = cls.folder / "web"
        cls.done = run("-m", "beonux_icons.web", "--out", cls.web)


class WebSubset(Exported):
    def test_the_web_subset_is_whole_and_inert(self):
        self.assertEqual(self.done.returncode, 0, self.done.stderr)
        count = len(list(self.web.rglob("*.svg")))
        self.assertIn(f"; {count} SVG files", self.done.stdout)
        checked = run("scripts/check_svgs.py", "--web", self.web)
        self.assertEqual((checked.returncode, checked.stdout), (0, f"svgs: {count} files, 0 with forbidden content\n"))
        marks = json.loads((self.web / "ssg-themes" / "index.json").read_text(encoding="utf-8"))
        listed = [name for mark in marks for name in mark["files"]]
        self.assertEqual(sorted(listed), sorted(p.name for p in (self.web / "ssg-themes").glob("*.svg")))

    def test_the_flags_alone_are_the_same_flags(self):
        alone = self.folder / "flags"
        done = run("-m", "beonux_icons.flags.web", "--out", alone)
        self.assertEqual(done.returncode, 0, done.stderr)
        files = sorted(p.name for p in alone.iterdir())
        self.assertIn(f"{len(files) - 1} SVG files", done.stdout)
        self.assertEqual(files, sorted(p.name for p in (self.web / "flags").iterdir()))
        for name in files:
            self.assertEqual((alone / name).read_bytes(), (self.web / "flags" / name).read_bytes(), name)
        index = {item["code"]: item for item in json.loads((alone / "index.json").read_text(encoding="utf-8"))}
        self.assertEqual(index["gb"], flags_web.entry("gb"))


class Review(Exported):
    def test_the_review_draws_every_picture_it_places(self):
        tools, out, cover = self.folder / "tools", self.folder / "review", self.folder / "cover.webp"
        stand_in(tools, "rsvg-convert")
        cover.write_bytes(b"not the Fold wallpaper")
        done = run(
            "-m", "tools.review", self.web, out, "--version", "9.8.7", "--epoch", "0", "--fold", cover, tools=tools
        )
        self.assertEqual(done.returncode, 0, done.stderr)
        texts = {p.name: p.read_text(encoding="utf-8") for p in out.glob("*.tex")}
        placed = {name for text in texts.values() for name in IMG.findall(text)}
        drawn = {p.relative_to(out).with_suffix("").as_posix() for p in out.rglob("*.pdf")}
        self.assertLessEqual(placed, drawn)
        self.assertEqual({name for name in drawn - placed if not name.startswith("brand/")}, set())
        self.assertEqual(len(calls(tools)), len(drawn))
        for name in placed:  # the stand-in copied the SVG it was given
            self.assertNotIn("currentColor", (out / f"{name}.pdf").read_text(encoding="utf-8"), name)
        pages = review.STATIC_PAGES + sum(text.count("\\reviewpage{") for text in texts.values())
        self.assertIn(f"\\reviewpages{{{pages}}}", texts["review-data.tex"])
        self.assertIn("\\reviewversion{9.8.7}\n\\reviewdate{January 1970}", texts["review-data.tex"])
        self.assertIn(f"review: 5 LaTeX files, {pages} pages, {len(drawn)} drawings\n", done.stdout)
        self.assertIn("does not match its pinned SHA-256: Dusk gradient cover", done.stdout)

    def test_a_long_family_is_split_in_numbered_pages(self):
        icons = self.folder / "long" / "icons"
        index = json.loads((self.web / "icons" / "index.json").read_text(encoding="utf-8"))
        icons.mkdir(parents=True)
        for count, heads in (
            (24, ["Icon family: Line"]),
            (25, ["Icon family: Line 1 of 2", "Icon family: Line 2 of 2"]),
        ):
            few = {"styles": ["line"], "icons": index["icons"][:count]}
            (icons / "index.json").write_text(json.dumps(few), encoding="utf-8")
            for icon in few["icons"]:
                for name in icon["files"]["line"].values():
                    (icons / name).parent.mkdir(parents=True, exist_ok=True)
                    (icons / name).write_bytes((self.web / "icons" / name).read_bytes())
            text = review.family_pages(review_art.Art(self.folder), self.folder / "long")
            self.assertEqual(re.findall(r"\\reviewpage\{Web\}\{Icon family\}\{line\}\{([^}]+)\}", text), heads)


class Cover(unittest.TestCase):
    """The cover's wallpaper is used only when it is the pinned one; nothing is fetched here."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)
        self.magick = str(stand_in(self.out / "tools", "magick", MAGICK))
        self.picture = b"the picture"
        self._patch(review_art, "FOLD_SHA256", hashlib.sha256(self.picture).hexdigest())
        self._patch(review_art, "MAGICK", self.magick)

    def _patch(self, *what) -> None:
        patcher = mock.patch.object(*what)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_the_pinned_picture_is_fetched_and_converted(self):
        with mock.patch("urllib.request.urlopen", return_value=io.BytesIO(self.picture)) as fetch:
            said = review_art.fold(self.out)
        self.assertRegex(said, r"^Fold wallpaper verified \([0-9a-f]{12}\): review-fold.png$")
        request = fetch.call_args.args[0]
        self.assertEqual(request.full_url, review_art.FOLD_URL)
        self.assertEqual(request.get_header("User-agent"), "beonux-icons make review")
        self.assertEqual((self.out / "review-fold.webp").read_bytes(), self.picture)
        self.assertTrue((self.out / "review-fold.png").exists())
        self.assertIn("exclude-chunks=date,time", calls(self.out / "tools")[0])

    def test_without_the_network_the_old_cover_goes(self):
        (self.out / "review-fold.png").write_text("old", encoding="utf-8")
        with mock.patch("urllib.request.urlopen", side_effect=OSError("offline")):
            self.assertEqual(review_art.fold(self.out), "Fold wallpaper unavailable (offline): Dusk gradient cover")
        self.assertFalse((self.out / "review-fold.png").exists())

    def test_a_failed_conversion_leaves_no_half_picture(self):
        local = self.out / "local.webp"
        local.write_bytes(self.picture)
        stand_in(self.out / "tools", "magick", MAGICK + "exit 3\n")
        said = review_art.fold(self.out, local)
        self.assertRegex(said, r"^Fold wallpaper not converted \(.*exit status 3.*\): Dusk gradient cover$")
        self.assertFalse((self.out / "review-fold.png").exists())


if __name__ == "__main__":
    unittest.main()
