"""Countdown timer running in a background thread."""
import threading
import time


class ExamTimer:
    def __init__(self, duration_minutes: int, on_expire=None):
        self.total     = duration_minutes * 60
        self.remaining = self.total
        self.running   = False
        self.on_expire = on_expire
        self._thread   = None
        self._lock     = threading.Lock()

    def start(self):
        self.running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self.running = False

    def _run(self):
        while self.running:
            time.sleep(1)
            with self._lock:
                if self.remaining > 0:
                    self.remaining -= 1
                if self.remaining <= 0:
                    self.running = False
                    if self.on_expire:
                        self.on_expire()
                    break

    def get_remaining(self) -> str:
        with self._lock:
            r = self.remaining
        m, s = divmod(r, 60)
        return f"{m:02d}:{s:02d}"

    def is_expired(self) -> bool:
        with self._lock:
            return self.remaining <= 0

    def elapsed_seconds(self) -> int:
        with self._lock:
            return self.total - self.remaining
