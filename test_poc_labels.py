import unittest

from poc_labels import normalize_label


class NormalizeLabelTests(unittest.TestCase):
    def test_mixed_case(self):
        self.assertEqual(normalize_label("Urgent"), "urgent")

    def test_surrounding_whitespace(self):
        self.assertEqual(normalize_label("  urgent\t"), "urgent")

    def test_internal_whitespace_is_collapsed(self):
        self.assertEqual(normalize_label("High  Priority"), "high priority")

    def test_mixed_whitespace_is_collapsed(self):
        self.assertEqual(normalize_label("High\t \nPriority"), "high priority")

    def test_empty_input(self):
        self.assertEqual(normalize_label(""), "")

    def test_whitespace_only_input(self):
        self.assertEqual(normalize_label(" \t\n "), "")


if __name__ == "__main__":
    unittest.main()