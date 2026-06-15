"""Per-subject progress tracking, persisted as JSON."""
import json
import os
from datetime import datetime

import config


def _load() -> dict:
    os.makedirs(config.SESSIONS_DIR, exist_ok=True)
    if not os.path.exists(config.PROGRESS_FILE):
        return {}
    with open(config.PROGRESS_FILE) as f:
        return json.load(f)


def _save(data: dict):
    with open(config.PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=2)


def record_attempt(subject_id: str, score: float):
    """Record a test run for a subject."""
    data = _load()
    entry = data.get(subject_id, {"attempts": 0, "best_score": 0.0, "status": "failed"})
    entry["attempts"]    += 1
    entry["last_attempt"] = datetime.now().isoformat()
    if score > entry["best_score"]:
        entry["best_score"] = score
    entry["status"] = "passed" if entry["best_score"] >= 0.75 else "failed"
    data[subject_id] = entry
    _save(data)


def get(subject_id: str) -> dict:
    return _load().get(subject_id, {})


def get_all() -> dict:
    return _load()


def reset_subject(subject_id: str):
    data = _load()
    data.pop(subject_id, None)
    _save(data)


def reset_all():
    _save({})


def summary(subjects: list) -> dict:
    """Return overall stats."""
    data = _load()
    total   = len(subjects)
    passed  = sum(1 for s in subjects if data.get(s["id"], {}).get("status") == "passed")
    tried   = sum(1 for s in subjects if s["id"] in data)
    return {"total": total, "tried": tried, "passed": passed}
