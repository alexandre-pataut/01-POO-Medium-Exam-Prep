"""Load and validate subject definitions from JSON files."""
import json
import os
from config import SUBJECTS_DIR

REQUIRED_KEYS = {
    "id", "title", "topics", "description", "constraints",
    "examples", "signatures", "success_criteria", "files_to_produce",
}


def load_all() -> list[dict]:
    subjects = []
    for fname in sorted(os.listdir(SUBJECTS_DIR)):
        if fname.endswith(".json"):
            path = os.path.join(SUBJECTS_DIR, fname)
            with open(path) as f:
                data = json.load(f)
            missing = REQUIRED_KEYS - data.keys()
            if missing:
                raise ValueError(f"{fname}: missing keys {missing}")
            subjects.append(data)
    return subjects


def load_by_id(subject_id: str) -> dict | None:
    for sub in load_all():
        if sub["id"] == subject_id:
            return sub
    return None


def random_subject(subjects: list[dict] | None = None) -> dict:
    import random
    pool = subjects or load_all()
    return random.choice(pool)
