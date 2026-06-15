import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import unittest
from subjects.loader import load_all, load_by_id, random_subject

REQUIRED_KEYS = {
    "id", "title", "topics", "description", "constraints",
    "examples", "signatures", "success_criteria", "files_to_produce",
}


class TestLoader(unittest.TestCase):

    def setUp(self):
        self.subjects = load_all()

    def test_loads_at_least_12(self):
        self.assertGreaterEqual(len(self.subjects), 12)

    def test_all_have_required_keys(self):
        for sub in self.subjects:
            missing = REQUIRED_KEYS - sub.keys()
            self.assertEqual(missing, set(), f"Subject {sub.get('id')} missing: {missing}")

    def test_ids_are_unique(self):
        ids = [s["id"] for s in self.subjects]
        self.assertEqual(len(ids), len(set(ids)))

    def test_load_by_id_found(self):
        sub = load_by_id("01")
        self.assertIsNotNone(sub)
        self.assertEqual(sub["id"], "01")

    def test_load_by_id_not_found(self):
        self.assertIsNone(load_by_id("99"))

    def test_random_subject_returns_valid(self):
        sub = random_subject(self.subjects)
        self.assertIn("id", sub)
        self.assertIn("title", sub)

    def test_examples_have_input_output(self):
        for sub in self.subjects:
            for ex in sub["examples"]:
                self.assertIn("input", ex, f"Subject {sub['id']} example missing 'input'")
                self.assertIn("output", ex, f"Subject {sub['id']} example missing 'output'")

    def test_files_to_produce_not_empty(self):
        for sub in self.subjects:
            self.assertGreater(len(sub["files_to_produce"]), 0, f"Subject {sub['id']}")

    def test_topics_not_empty(self):
        for sub in self.subjects:
            self.assertGreater(len(sub["topics"]), 0, f"Subject {sub['id']}")


if __name__ == "__main__":
    unittest.main()
