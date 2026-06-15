"""Session creation, persistence, and state management."""
import json
import os
from datetime import datetime

import config


class Session:
    def __init__(
        self,
        name: str,
        subject_id: str,
        duration_minutes: int,
        mode: str = "exam",
    ):
        self.id               = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        self.name             = name
        self.subject_id       = subject_id
        self.duration_minutes = duration_minutes
        self.mode             = mode  # "exam" | "training"
        self.created_at       = datetime.now().isoformat()
        self.status           = "active"  # active | completed | abandoned
        self.score            = None
        self.passed           = None
        self.elapsed_seconds  = 0
        self.attempts         = []

    # ─── Persistence ───────────────────────────────────────────────

    def save(self):
        os.makedirs(config.SESSIONS_DIR, exist_ok=True)
        path = os.path.join(config.SESSIONS_DIR, f"{self.id}.json")
        with open(path, "w") as f:
            json.dump(self._to_dict(), f, indent=2)
        # also write active pointer
        with open(config.ACTIVE_SESSION, "w") as f:
            json.dump({"session_id": self.id}, f)

    def complete(self, score: float, elapsed_seconds: int):
        self.status          = "completed"
        self.score           = score
        self.passed          = score >= 0.75
        self.elapsed_seconds = elapsed_seconds
        self._clear_active()
        self.save()

    def abandon(self):
        self.status = "abandoned"
        self._clear_active()
        self.save()

    def _clear_active(self):
        if os.path.exists(config.ACTIVE_SESSION):
            os.remove(config.ACTIVE_SESSION)

    def _to_dict(self) -> dict:
        return {
            "id":               self.id,
            "name":             self.name,
            "subject_id":       self.subject_id,
            "duration_minutes": self.duration_minutes,
            "mode":             self.mode,
            "created_at":       self.created_at,
            "status":           self.status,
            "score":            self.score,
            "passed":           self.passed,
            "elapsed_seconds":  self.elapsed_seconds,
            "attempts":         self.attempts,
        }

    # ─── Class helpers ─────────────────────────────────────────────

    @classmethod
    def load(cls, session_id: str) -> "Session":
        path = os.path.join(config.SESSIONS_DIR, f"{session_id}.json")
        with open(path) as f:
            data = json.load(f)
        s = object.__new__(cls)
        s.__dict__.update(data)
        return s

    @classmethod
    def load_active(cls) -> "Session | None":
        if not os.path.exists(config.ACTIVE_SESSION):
            return None
        with open(config.ACTIVE_SESSION) as f:
            ref = json.load(f)
        try:
            return cls.load(ref["session_id"])
        except FileNotFoundError:
            return None

    @classmethod
    def list_all(cls) -> list[dict]:
        sessions = []
        if not os.path.exists(config.SESSIONS_DIR):
            return sessions
        for fname in sorted(os.listdir(config.SESSIONS_DIR)):
            if fname.endswith(".json") and fname not in ("active.json", "progress.json"):
                path = os.path.join(config.SESSIONS_DIR, fname)
                with open(path) as f:
                    sessions.append(json.load(f))
        return sessions
