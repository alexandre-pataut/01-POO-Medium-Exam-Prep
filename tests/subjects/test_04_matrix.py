import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from matrix import Matrix
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "matrix.py not found in rendu/")
class TestMatrix(unittest.TestCase):

    def test_rows_cols(self):
        m = Matrix([[1, 2, 3], [4, 5, 6]])
        self.assertEqual(m.rows, 2)
        self.assertEqual(m.cols, 3)

    def test_add(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a.add(b), Matrix([[6, 8], [10, 12]]))

    def test_add_incompatible_raises(self):
        with self.assertRaises(ValueError):
            Matrix([[1, 2]]).add(Matrix([[1], [2]]))

    def test_transpose_square(self):
        m = Matrix([[1, 2], [3, 4]])
        self.assertEqual(m.transpose(), Matrix([[1, 3], [2, 4]]))

    def test_transpose_rectangular(self):
        m = Matrix([[1, 2, 3], [4, 5, 6]])
        t = m.transpose()
        self.assertEqual(t.rows, 3)
        self.assertEqual(t.cols, 2)

    def test_multiply(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[2, 0], [1, 2]])
        self.assertEqual(a.multiply(b), Matrix([[4, 4], [10, 8]]))

    def test_multiply_incompatible_raises(self):
        with self.assertRaises(ValueError):
            Matrix([[1, 2]]).multiply(Matrix([[1, 2]]))

    def test_eq_true(self):
        self.assertEqual(Matrix([[1, 2]]), Matrix([[1, 2]]))

    def test_eq_false(self):
        self.assertNotEqual(Matrix([[1, 2]]), Matrix([[1, 3]]))

    def test_identity_multiply(self):
        a = Matrix([[1, 2], [3, 4]])
        I = Matrix([[1, 0], [0, 1]])
        self.assertEqual(a.multiply(I), a)


if __name__ == "__main__":
    unittest.main()
