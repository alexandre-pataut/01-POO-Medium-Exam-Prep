import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from word_freq import count_words, top_n, frequency_report
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "word_freq.py not found in rendu/")
class TestWordFrequency(unittest.TestCase):

    def test_basic_count(self):
        result = count_words("hello world hello")
        self.assertEqual(result.get("hello"), 2)
        self.assertEqual(result.get("world"), 1)

    def test_case_insensitive(self):
        result = count_words("Hello HELLO hello")
        self.assertEqual(result.get("hello"), 3)

    def test_punctuation_stripped(self):
        result = count_words("hello! world.")
        self.assertIn("hello", result)
        self.assertIn("world", result)
        self.assertNotIn("hello!", result)

    def test_empty_string(self):
        self.assertEqual(count_words(""), {})

    def test_top_n_basic(self):
        result = top_n("the cat sat on the mat the", 2)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0][0], "the")
        self.assertEqual(result[0][1], 3)

    def test_top_n_sorted_alpha_tiebreak(self):
        result = top_n("cat bat rat", 3)
        words = [r[0] for r in result]
        self.assertEqual(words, sorted(words))

    def test_top_n_raises_invalid(self):
        with self.assertRaises(ValueError):
            top_n("hello world", 0)

    def test_top_n_with_negative(self):
        with self.assertRaises(ValueError):
            top_n("hello", -1)

    def test_frequency_report_returns_string(self):
        result = frequency_report("hello world hello")
        self.assertIsInstance(result, str)
        self.assertIn("hello", result)

    def test_count_returns_dict(self):
        self.assertIsInstance(count_words("hello"), dict)


if __name__ == "__main__":
    unittest.main()
