import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from binary_search import binary_search, binary_search_recursive, bisect_insert
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "binary_search.py not found in rendu/")
class TestBinarySearch(unittest.TestCase):

    def test_found_middle(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 5), 2)

    def test_found_first(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 1), 0)

    def test_found_last(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 9), 4)

    def test_not_found(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 4), -1)

    def test_empty_list(self):
        self.assertEqual(binary_search([], 1), -1)

    def test_single_element_found(self):
        self.assertEqual(binary_search([42], 42), 0)

    def test_single_element_not_found(self):
        self.assertEqual(binary_search([42], 1), -1)

    def test_recursive_found(self):
        self.assertEqual(binary_search_recursive([1, 3, 5, 7, 9], 7), 3)

    def test_recursive_not_found(self):
        self.assertEqual(binary_search_recursive([1, 3, 5], 4), -1)

    def test_recursive_empty(self):
        self.assertEqual(binary_search_recursive([], 1), -1)

    def test_bisect_insert_middle(self):
        self.assertEqual(bisect_insert([1, 3, 5, 7], 4), 2)

    def test_bisect_insert_beginning(self):
        self.assertEqual(bisect_insert([3, 5, 7], 1), 0)

    def test_bisect_insert_end(self):
        self.assertEqual(bisect_insert([1, 3, 5], 9), 3)

    def test_bisect_insert_empty(self):
        self.assertEqual(bisect_insert([], 5), 0)


if __name__ == "__main__":
    unittest.main()
