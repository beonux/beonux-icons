"""The colours of a state are those of the guide: the same colour always means the same."""

from __future__ import annotations

import unittest

from beonux_icons.catalog import status

# The appendix "Status" of the Design Guidelines, and its page on privacy indicators.
GUIDE = {
    "battery-low": "status-warn",
    "battery-caution": "status-critical",
    "battery-empty": "status-critical",
    "security-high": "status-ok",
    "security-medium": "status-warn",
    "security-low": "status-critical",
    "camera-in-use": "status-ok",
    "microphone-in-use": "status-warn",
    "screen-recording": "status-critical",
}


class StatusColours(unittest.TestCase):
    """What a person reads from the colour before the shape."""

    def test_every_state_has_the_colour_of_the_guide(self):
        """A new drawing keeps the meaning of its colour."""
        for name, token in GUIDE.items():
            with self.subTest(name=name):
                self.assertEqual(status.ENTRIES["status"][name].token, token)


if __name__ == "__main__":
    unittest.main()
