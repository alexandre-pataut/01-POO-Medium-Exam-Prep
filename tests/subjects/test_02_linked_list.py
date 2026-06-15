import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../rendu')))
import unittest

try:
    from linked_list import LinkedList
    SKIP = False
except ImportError:
    SKIP = True

@unittest.skipIf(SKIP, "linked_list.py not found in rendu/")
class TestLinkedList(unittest.TestCase):

    def test_append_str(self):
        ll = LinkedList(); ll.append(1); ll.append(2); ll.append(3)
        self.assertEqual(str(ll), "1 -> 2 -> 3 -> None")

    def test_prepend(self):
        ll = LinkedList(); ll.prepend(3); ll.prepend(2); ll.prepend(1)
        self.assertEqual(str(ll), "1 -> 2 -> 3 -> None")

    def test_len(self):
        ll = LinkedList()
        for v in [1, 2, 3]: ll.append(v)
        self.assertEqual(len(ll), 3)

    def test_len_empty(self):
        self.assertEqual(len(LinkedList()), 0)

    def test_find_true(self):
        ll = LinkedList(); ll.append(5)
        self.assertTrue(ll.find(5))

    def test_find_false(self):
        ll = LinkedList(); ll.append(5)
        self.assertFalse(ll.find(99))

    def test_remove_middle(self):
        ll = LinkedList()
        for v in [1, 2, 3]: ll.append(v)
        ll.remove(2)
        self.assertEqual(str(ll), "1 -> 3 -> None")

    def test_remove_head(self):
        ll = LinkedList()
        ll.append(1); ll.append(2)
        ll.remove(1)
        self.assertEqual(str(ll), "2 -> None")

    def test_remove_tail(self):
        ll = LinkedList()
        ll.append(1); ll.append(2)
        ll.remove(2)
        self.assertEqual(str(ll), "1 -> None")

    def test_remove_not_found_raises(self):
        ll = LinkedList(); ll.append(1)
        with self.assertRaises(ValueError):
            ll.remove(99)

    def test_iter(self):
        ll = LinkedList()
        for v in [10, 20, 30]: ll.append(v)
        self.assertEqual(list(ll), [10, 20, 30])

    def test_remove_only_element(self):
        ll = LinkedList(); ll.append(1)
        ll.remove(1)
        self.assertEqual(len(ll), 0)


if __name__ == "__main__":
    unittest.main()
