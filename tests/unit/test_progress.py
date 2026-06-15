import sys, os, tempfile, shutil
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import unittest

import config
_orig_progress  = config.PROGRESS_FILE
_orig_sessions  = config.SESSIONS_DIR


def setUpModule():
    config.SESSIONS_DIR = tempfile.mkdtemp()
    config.PROGRESS_FILE = os.path.join(config.SESSIONS_DIR, "progress.json")


def tearDownModule():
    shutil.rmtree(config.SESSIONS_DIR)
    config.SESSIONS_DIR = _orig_sessions
    config.PROGRESS_FILE = _orig_progress


from core import progress


class TestProgress(unittest.TestCase):

    def setUp(self):
        progress.reset_all()

    def test_get_empty(self):
        self.assertEqual(progress.get("01"), {})

    def test_record_attempt(self):
        progress.record_attempt("01", 0.9)
        p = progress.get("01")
        self.assertEqual(p["attempts"], 1)
        self.assertAlmostEqual(p["best_score"], 0.9)
        self.assertEqual(p["status"], "passed")

    def test_record_fail(self):
        progress.record_attempt("02", 0.4)
        self.assertEqual(progress.get("02")["status"], "failed")

    def test_best_score_updates(self):
        progress.record_attempt("01", 0.5)
        progress.record_attempt("01", 0.8)
        self.assertAlmostEqual(progress.get("01")["best_score"], 0.8)

    def test_best_score_no_downgrade(self):
        progress.record_attempt("01", 0.9)
        progress.record_attempt("01", 0.3)
        self.assertAlmostEqual(progress.get("01")["best_score"], 0.9)

    def test_attempts_increments(self):
        for _ in range(5):
            progress.record_attempt("01", 0.5)
        self.assertEqual(progress.get("01")["attempts"], 5)

    def test_reset_subject(self):
        progress.record_attempt("01", 0.9)
        progress.reset_subject("01")
        self.assertEqual(progress.get("01"), {})

    def test_reset_all(self):
        progress.record_attempt("01", 0.9)
        progress.record_attempt("02", 0.5)
        progress.reset_all()
        self.assertEqual(progress.get_all(), {})

    def test_summary(self):
        progress.record_attempt("01", 0.9)
        progress.record_attempt("02", 0.4)
        subjects = [{"id": "01"}, {"id": "02"}, {"id": "03"}]
        s = progress.summary(subjects)
        self.assertEqual(s["total"], 3)
        self.assertEqual(s["tried"], 2)
        self.assertEqual(s["passed"], 1)


if __name__ == "__main__":
    unittest.main()
