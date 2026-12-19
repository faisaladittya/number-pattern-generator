"""Unit tests for number_pattern.

Run with:  python -m unittest test_number_pattern.py
"""

import unittest

from number_pattern import number_pattern


class TestNumberPattern(unittest.TestCase):
    def test_single_number(self):
        self.assertEqual(number_pattern(1), "1")

    def test_small_pattern(self):
        self.assertEqual(number_pattern(4), "1 2 3 4")

    def test_two_digit_numbers(self):
        self.assertEqual(
            number_pattern(12),
            "1 2 3 4 5 6 7 8 9 10 11 12",
        )

    def test_zero_is_rejected(self):
        self.assertEqual(
            number_pattern(0),
            "Argument must be an integer greater than 0.",
        )

    def test_negative_is_rejected(self):
        self.assertEqual(
            number_pattern(-3),
            "Argument must be an integer greater than 0.",
        )

    def test_string_is_rejected(self):
        self.assertEqual(
            number_pattern("5"),
            "Argument must be an integer value.",
        )

    def test_float_is_rejected(self):
        self.assertEqual(
            number_pattern(2.5),
            "Argument must be an integer value.",
        )

    def test_boolean_is_rejected(self):
        # bool is a subclass of int in Python, so True/False
        # must be checked separately.
        self.assertEqual(
            number_pattern(True),
            "Argument must be an integer value.",
        )


if __name__ == "__main__":
    unittest.main()
