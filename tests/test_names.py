"""Every theme can be checked out on a case-insensitive filesystem."""

from __future__ import annotations

import collections
import unittest

from beonux_icons import catalog


class CaseInsensitiveNames(unittest.TestCase):
    def test_no_two_names_in_a_context_differ_only_in_case(self):
        reg = catalog.load()
        for ctx in set(reg.entries) | set(reg.aliases):
            names = set(reg.entries.get(ctx, {})) | set(reg.aliases.get(ctx, {}))
            folded = collections.Counter(n.casefold() for n in names)
            clashes = sorted(n for n in names if folded[n.casefold()] > 1)
            with self.subTest(context=ctx):
                self.assertEqual(clashes, [])


if __name__ == "__main__":
    unittest.main()
