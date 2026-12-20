"""The README demo follows the Design Guidelines' layout and motion.

The guide's springs settle within 300 ms (Motion), niri keeps the focused
column in view and never lets a window under the bar or the dock (Windows and
the strip), every frame draws only icons the build ships, and nothing is held
shorter than a GIF can show.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from tools import demo, shell

THEMES = Path(__file__).resolve().parent.parent / "themes"


class Springs(unittest.TestCase):
    def test_no_shell_spring_takes_longer_than_300_ms(self):
        # "No shell animation takes longer than 300 ms to settle."
        for curve in (demo.WINDOW_OPEN, demo.SCROLL, demo.PANEL, demo.OVERVIEW, demo.HOVER):
            late = [ms for ms in range(300, 1000) if abs(1 - demo.spring(ms / 1000, *curve)) > 0.01]
            self.assertEqual(late, [], curve)

    def test_window_open_overshoots_and_scroll_does_not(self):
        samples = [i / 1000 for i in range(0, 600, 5)]
        self.assertGreater(max(demo.spring(t, *demo.WINDOW_OPEN) for t in samples), 1.0)
        self.assertLessEqual(max(demo.spring(t, *demo.SCROLL) for t in samples), 1.0)


class Story(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frames = demo.story()

    def test_the_focused_column_ends_in_view(self):
        last = self.frames[-1]
        _, x, w = demo._columns(last.wins, last.scroll)[-1]
        self.assertGreaterEqual(x, shell.GAP)
        self.assertLessEqual(x + w, shell.W - shell.GAP)

    def test_windows_stay_between_bar_and_dock(self):
        self.assertEqual(shell.TOP, shell.BAR_Y + shell.BAR_H + shell.GAP)
        self.assertEqual(shell.BOTTOM, shell.DOCK_Y - shell.GAP)

    def test_the_story_visits_every_surface_and_both_appearances(self):
        self.assertEqual(self.frames[-1].wins, ("yazi", "kitty", "beonux-ctl"))
        self.assertEqual({f.theme for f in self.frames}, {"dark", "light"})
        for field in ("launcher", "cc", "overview"):
            self.assertTrue(any(getattr(f, field) > 0.99 for f in self.frames), field)

    def test_every_frame_is_long_enough_for_a_gif(self):
        self.assertTrue(all(f.delay >= 2 for f in self.frames))

    def test_every_frame_draws_built_icons_only(self):
        # Paint.place raises on an icon the build does not ship.
        walls = {"dark": "image/png;base64,", "light": "image/png;base64,"}
        seen = set()
        for st in self.frames:
            key = (st.theme, st.wins, st.query, st.launcher > 0, st.cc > 0, st.hover)
            if key not in seen:
                seen.add(key)
                self.assertNotIn("currentColor", demo.compose(st, THEMES, walls))

    def test_a_missing_icon_fails_loudly(self):
        p = shell.Paint(demo.Icons(THEMES, "dark"), "dark")
        with self.assertRaises(FileNotFoundError):
            p.app("no-such-app", (0, 0), 44)


if __name__ == "__main__":
    unittest.main()
