import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from fibonacci import fib_recursive, fib_memoized, fib_iterative, fib_generator, fib_sequence
    SKIP = False
except ImportError:
    SKIP = True

EXPECTED = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

@unittest.skipIf(SKIP, "fibonacci.py not found in rendu/")
class TestFibonacci(unittest.TestCase):

    def test_recursive_values(self):
        for i, v in enumerate(EXPECTED[:8]):
            self.assertEqual(fib_recursive(i), v, f"fib_recursive({i})")

    def test_memoized_values(self):
        for i, v in enumerate(EXPECTED):
            self.assertEqual(fib_memoized(i), v, f"fib_memoized({i})")

    def test_iterative_values(self):
        for i, v in enumerate(EXPECTED):
            self.assertEqual(fib_iterative(i), v, f"fib_iterative({i})")

    def test_memoized_large(self):
        self.assertEqual(fib_memoized(30), 832040)

    def test_iterative_large(self):
        self.assertEqual(fib_iterative(30), 832040)

    def test_recursive_raises_negative(self):
        with self.assertRaises(ValueError):
            fib_recursive(-1)

    def test_iterative_raises_negative(self):
        with self.assertRaises(ValueError):
            fib_iterative(-1)

    def test_generator_values(self):
        result = list(fib_generator(8))
        self.assertEqual(result, EXPECTED[:8])

    def test_sequence(self):
        self.assertEqual(fib_sequence(6), EXPECTED[:7])

    def test_sequence_zero(self):
        self.assertEqual(fib_sequence(0), [0])

    def test_memoized_no_lru_cache(self):
        import inspect
        src = inspect.getsource(fib_memoized)
        self.assertNotIn("lru_cache", src)


if __name__ == "__main__":
    unittest.main()
