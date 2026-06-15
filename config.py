import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SUBJECTS_DIR    = os.path.join(BASE_DIR, "subjects", "data")
SESSIONS_DIR    = os.path.join(BASE_DIR, "sessions")
RENDU_DIR       = os.path.join(BASE_DIR, "rendu")
TESTS_DIR       = os.path.join(BASE_DIR, "tests", "subjects")
LOGS_DIR        = os.path.join(BASE_DIR, "logs")
PROGRESS_FILE   = os.path.join(BASE_DIR, "sessions", "progress.json")
ACTIVE_SESSION  = os.path.join(BASE_DIR, "sessions", "active.json")

EXAM_DURATION_DEFAULT = 45   # minutes
PASS_THRESHOLD        = 0.75  # 75% tests must pass to succeed
VERSION               = "1.0.0"
APP_NAME              = "python-medium-examshell"
