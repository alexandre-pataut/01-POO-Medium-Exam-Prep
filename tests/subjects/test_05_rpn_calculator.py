import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from rpn import evaluate_rpn, infix_to_rpn
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "rpn.py not found in rendu/")
class TestRPN(unittest.TestCase):

    def test_addition(self):
        self.assertAlmostEqual(evaluate_rpn("3 4 +"), 7.0)

    def test_subtraction(self):
        self.assertAlmostEqual(evaluate_rpn("10 3 -"), 7.0)

    def test_multiplication(self):
        self.assertAlmostEqual(evaluate_rpn("3 4 *"), 12.0)

    def test_division(self):
        self.assertAlmostEqual(evaluate_rpn("10 2 /"), 5.0)

    def test_power(self):
        self.assertAlmostEqual(evaluate_rpn("2 3 **"), 8.0)

    def test_complex_expression(self):
        self.assertAlmostEqual(evaluate_rpn("5 1 2 + 4 * + 3 -"), 14.0)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate_rpn("5 0 /")

    def test_unknown_token(self):
        with self.assertRaises((ValueError, KeyError)):
            evaluate_rpn("5 3 @")

    def test_returns_float(self):
        self.assertIsInstance(evaluate_rpn("1 2 +"), float)

    def test_infix_simple(self):
        result = evaluate_rpn(infix_to_rpn("3 + 4"))
        self.assertAlmostEqual(result, 7.0)

    def test_infix_precedence(self):
        # 3 + 4 * 2 = 11
        result = evaluate_rpn(infix_to_rpn("3 + 4 * 2"))
        self.assertAlmostEqual(result, 11.0)


if __name__ == "__main__":
    unittest.main()
