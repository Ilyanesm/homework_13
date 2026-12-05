import unittest

from tags import normalize_tag


class TagTests(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual(normalize_tag("PYTHON"), "python")

    def test_ready_tag(self):
        self.assertEqual(normalize_tag("git"), "git")

    def test_trims_surrounding_spaces(self):
        self.assertEqual(normalize_tag("  Python  "), "python")

    def test_rejects_whitespace_only_tag(self):
        with self.assertRaises(ValueError):
            normalize_tag("   ")
