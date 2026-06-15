import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from roman import int_to_roman, roman_to_int
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "roman.py not found in rendu/")
class TestRomanNumbers(unittest.TestCase):

    def test_int_to_roman_basic(self):
        cases = [(1, "I"), (4, "IV"), (5, "V"), (9, "IX"), (10, "X"),
                 (40, "XL"), (50, "L"), (90, "XC"), (100, "C"),
                 (400, "CD"), (500, "D"), (900, "CM"), (1000, "M")]
        for n, expected in cases:
            self.assertEqual(int_to_roman(n), expected, f"int_to_roman({n})")

    def test_int_to_roman_complex(self):
        self.assertEqual(int_to_roman(1994), "MCMXCIV")
        self.assertEqual(int_to_roman(3999), "MMMCMXCIX")
        self.assertEqual(int_to_roman(58), "LVIII")

    def test_roman_to_int_basic(self):
        cases = [("I", 1), ("IV", 4), ("IX", 9), ("XL", 40),
                 ("XC", 90), ("CD", 400), ("CM", 900)]
        for s, expected in cases:
            self.assertEqual(roman_to_int(s), expected, f"roman_to_int({s})")

    def test_roman_to_int_complex(self):
        self.assertEqual(roman_to_int("MCMXCIV"), 1994)
        self.assertEqual(roman_to_int("LVIII"), 58)

    def test_roundtrip(self):
        for n in [1, 4, 9, 14, 42, 399, 1000, 1994, 2024, 3999]:
            self.assertEqual(roman_to_int(int_to_roman(n)), n)

    def test_out_of_range_low(self):
        with self.assertRaises(ValueError):
            int_to_roman(0)

    def test_out_of_range_high(self):
        with self.assertRaises(ValueError):
            int_to_roman(4000)


if __name__ == "__main__":
    unittest.main()
