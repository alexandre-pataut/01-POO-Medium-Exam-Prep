import sys, os, json, tempfile, shutil
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
import unittest

# Redirect sessions dir to a temp dir for testing
import config
_orig_sessions = config.SESSIONS_DIR
_orig_active   = config.ACTIVE_SESSION


def setUpModule():
    config.SESSIONS_DIR = tempfile.mkdtemp()
    config.ACTIVE_SESSION = os.path.join(config.SESSIONS_DIR, "active.json")


def tearDownModule():
    shutil.rmtree(config.SESSIONS_DIR)
    config.SESSIONS_DIR = _orig_sessions
    config.ACTIVE_SESSION = _orig_active


from core.session import Session


class TestSession(unittest.TestCase):

    def test_create_session(self):
        s = Session("test", "01", 45)
        self.assertEqual(s.name, "test")
        self.assertEqual(s.subject_id, "01")
        self.assertEqual(s.duration_minutes, 45)
        self.assertEqual(s.status, "active")

    def test_save_creates_file(self):
        s = Session("mysession", "02", 30)
        s.save()
        path = os.path.join(config.SESSIONS_DIR, f"{s.id}.json")
        self.assertTrue(os.path.exists(path))

    def test_load_roundtrip(self):
        s = Session("roundtrip", "03", 60)
        s.save()
        loaded = Session.load(s.id)
        self.assertEqual(loaded.name, s.name)
        self.assertEqual(loaded.subject_id, s.subject_id)
        self.assertEqual(loaded.duration_minutes, s.duration_minutes)

    def test_complete(self):
        s = Session("done", "01", 45)
        s.save()
        s.complete(score=0.8, elapsed_seconds=1800)
        self.assertEqual(s.status, "completed")
        self.assertAlmostEqual(s.score, 0.8)
        self.assertTrue(s.passed)

    def test_complete_fail(self):
        s = Session("fail", "01", 45)
        s.save()
        s.complete(score=0.5, elapsed_seconds=1800)
        self.assertFalse(s.passed)

    def test_abandon(self):
        s = Session("abandon", "01", 45)
        s.save()
        s.abandon()
        self.assertEqual(s.status, "abandoned")

    def test_list_all(self):
        Session("list1", "01", 45).save()
        Session("list2", "02", 30).save()
        sessions = Session.list_all()
        names = [s["name"] for s in sessions]
        self.assertIn("list1", names)
        self.assertIn("list2", names)


if __name__ == "__main__":
    unittest.main()
