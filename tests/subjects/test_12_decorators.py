import sys, os, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from decorators import timer, retry, memoize, validate_args
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "decorators.py not found in rendu/")
class TestDecorators(unittest.TestCase):

    # ── @timer ──────────────────────────────────────────────────────

    def test_timer_returns_value(self):
        @timer
        def add(a, b): return a + b
        self.assertEqual(add(2, 3), 5)

    def test_timer_preserves_name(self):
        @timer
        def my_func(): pass
        self.assertEqual(my_func.__name__, "my_func")

    # ── @retry ──────────────────────────────────────────────────────

    def test_retry_success_first_try(self):
        call_count = [0]
        @retry(3)
        def ok():
            call_count[0] += 1
            return 42
        self.assertEqual(ok(), 42)
        self.assertEqual(call_count[0], 1)

    def test_retry_all_fail(self):
        call_count = [0]
        @retry(3)
        def flaky():
            call_count[0] += 1
            raise ValueError("oops")
        with self.assertRaises(ValueError):
            flaky()
        self.assertEqual(call_count[0], 3)

    def test_retry_succeeds_on_second(self):
        call_count = [0]
        @retry(3)
        def sometimes():
            call_count[0] += 1
            if call_count[0] < 2:
                raise RuntimeError("not yet")
            return "ok"
        self.assertEqual(sometimes(), "ok")
        self.assertEqual(call_count[0], 2)

    def test_retry_preserves_name(self):
        @retry(2)
        def my_func(): pass
        self.assertEqual(my_func.__name__, "my_func")

    # ── @memoize ────────────────────────────────────────────────────

    def test_memoize_correct_value(self):
        @memoize
        def square(n): return n * n
        self.assertEqual(square(5), 25)

    def test_memoize_caches(self):
        call_count = [0]
        @memoize
        def expensive(n):
            call_count[0] += 1
            return n * 2
        expensive(10); expensive(10)
        self.assertEqual(call_count[0], 1)

    def test_memoize_fib(self):
        @memoize
        def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)
        self.assertEqual(fib(20), 6765)

    def test_memoize_preserves_name(self):
        @memoize
        def my_func(): pass
        self.assertEqual(my_func.__name__, "my_func")

    # ── @validate_args ──────────────────────────────────────────────

    def test_validate_args_correct_types(self):
        @validate_args
        def add(x: int, y: int) -> int: return x + y
        self.assertEqual(add(1, 2), 3)

    def test_validate_args_wrong_type(self):
        @validate_args
        def add(x: int, y: int) -> int: return x + y
        with self.assertRaises(TypeError):
            add("a", 1)

    def test_validate_args_preserves_name(self):
        @validate_args
        def my_func(x: int): pass
        self.assertEqual(my_func.__name__, "my_func")


if __name__ == "__main__":
    unittest.main()
