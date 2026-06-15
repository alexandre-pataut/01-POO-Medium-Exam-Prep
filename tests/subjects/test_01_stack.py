import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from stack import Stack
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "stack.py not found in rendu/")
class TestStack(unittest.TestCase):

    def test_push_and_peek(self):
        s = Stack()
        s.push(1)
        self.assertEqual(s.peek(), 1)

    def test_push_multiple_peek_top(self):
        s = Stack()
        s.push(1); s.push(2); s.push(3)
        self.assertEqual(s.peek(), 3)

    def test_pop_returns_top(self):
        s = Stack()
        s.push(10); s.push(20)
        self.assertEqual(s.pop(), 20)

    def test_pop_decreases_length(self):
        s = Stack()
        s.push(1); s.push(2)
        s.pop()
        self.assertEqual(len(s), 1)

    def test_is_empty_true(self):
        self.assertTrue(Stack().is_empty())

    def test_is_empty_false(self):
        s = Stack(); s.push(1)
        self.assertFalse(s.is_empty())

    def test_len(self):
        s = Stack()
        for i in range(5):
            s.push(i)
        self.assertEqual(len(s), 5)

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            Stack().pop()

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            Stack().peek()

    def test_repr(self):
        s = Stack(); s.push(1); s.push(2); s.push(3)
        r = repr(s)
        self.assertIn("3", r)
        self.assertIn("Stack", r)

    def test_iter_top_first(self):
        s = Stack(); s.push(1); s.push(2); s.push(3)
        items = list(s)
        self.assertEqual(items[0], 3)
        self.assertEqual(items[-1], 1)

    def test_generic_types(self):
        s = Stack()
        s.push("hello"); s.push(3.14); s.push(None)
        self.assertEqual(s.pop(), None)
        self.assertAlmostEqual(s.pop(), 3.14)


if __name__ == "__main__":
    unittest.main()
