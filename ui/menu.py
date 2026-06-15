"""All menu flows: main, exam, training, review."""
import os
import sys
import time

import ui.colors as c
from ui.display import (
    banner, section, hr, clear, prompt, ask_choice,
    print_subject, print_test_results, print_progress,
    print_hints, print_review,
)
from core.session  import Session
from core.timer    import ExamTimer
from core import runner, progress
from subjects.loader import load_all, random_subject, load_by_id
from config import RENDU_DIR, EXAM_DURATION_DEFAULT


class Menu:
    def __init__(self):
        self.subjects = load_all()

    # ─── Entry ─────────────────────────────────────────────────────

    def run(self):
        while True:
            banner()
            stats = progress.summary(self.subjects)
            print(c.dim(f"  {stats['passed']}/{stats['total']} subjects passed  ·  "
                        f"{stats['tried']} tried"))

            # Detect interrupted exam
            active = Session.load_active()
            if active:
                print(c.warn(f"\n  ! Active session detected: {active.name}  "
                             f"(subject {active.subject_id})"))

            choice = ask_choice([
                ("e", "Exam mode    — timed, single random subject"),
                ("t", "Training     — free navigation, all subjects"),
                ("r", "Review       — tips, common errors, history"),
                ("p", "Progress     — per-subject score table"),
                ("h", "Help"),
                ("q", "Quit"),
            ])

            if choice == "e":
                self._exam_mode(resume=active)
            elif choice == "t":
                self._training_mode()
            elif choice == "r":
                self._review_mode()
            elif choice == "p":
                self._progress_mode()
            elif choice == "h":
                self._help()
            elif choice == "q":
                print(c.dim("\n  Bye.\n"))
                sys.exit(0)

    # ─── Exam mode ─────────────────────────────────────────────────

    def _exam_mode(self, resume: Session | None = None):
        banner()
        section("Exam mode")

        if resume:
            choice = ask_choice([
                ("c", f"Continue session '{resume.name}'  (subject {resume.subject_id})"),
                ("n", "Start a new session (abandon current)"),
                ("b", "Back"),
            ])
            if choice == "b":
                return
            if choice == "n":
                resume.abandon()
                resume = None

        if resume is None:
            name = prompt("Session name (leave blank for auto):") or \
                   f"session_{time.strftime('%H%M%S')}"
            dur  = self._ask_duration()
            sub  = random_subject(self.subjects)
            session = Session(name=name, subject_id=sub["id"], duration_minutes=dur)
            session.save()
        else:
            session = resume
            sub     = load_by_id(session.subject_id)

        os.makedirs(RENDU_DIR, exist_ok=True)

        # Timer with expiry callback
        expired_flag = [False]
        def on_expire():
            expired_flag[0] = True

        timer = ExamTimer(session.duration_minutes, on_expire=on_expire)
        timer.start()

        self._exam_loop(session, sub, timer, expired_flag)

    def _exam_loop(self, session: Session, sub: dict, timer: ExamTimer, expired_flag: list):
        last_results = None
        while True:
            if expired_flag[0]:
                banner()
                print(c.err("\n  Time's up!"))
                if last_results:
                    print_test_results(last_results)
                else:
                    print(c.dim("  No tests run."))
                self._finalize(session, last_results, timer)
                return

            banner()
            remaining = timer.get_remaining()
            color = c.BRED if int(remaining.split(":")[0]) < 5 else c.BGREEN
            print(f"  {c.bold('Timer:')} {color}{remaining}{c.RESET}  ·  "
                  f"Session: {c.bold(session.name)}  ·  "
                  f"Subject: {c.bold(sub['id'])}")
            hr()

            choice = ask_choice([
                ("v", "View subject"),
                ("t", "Run tests"),
                ("s", "Submit & finish"),
                ("h", "Hints"),
                ("q", "Abandon session"),
            ])

            if choice == "v":
                print_subject(sub)
                input(c.dim("  [Enter to continue]"))

            elif choice == "t":
                missing = runner.check_file_exists(sub)
                if missing:
                    print(c.warn(f"\n  Missing files: {', '.join(missing)}"))
                    print(c.dim(f"  Create them in rendu/"))
                    input(c.dim("  [Enter]"))
                    continue
                print(c.dim("\n  Running tests..."))
                last_results = runner.run_tests(sub["id"])
                progress.record_attempt(sub["id"], last_results["score"])
                print_test_results(last_results)
                input(c.dim("  [Enter to continue]"))

            elif choice == "s":
                confirm = ask_choice([
                    ("y", "Yes, submit and end the session"),
                    ("n", "No, keep working"),
                ])
                if confirm == "y":
                    timer.stop()
                    if last_results is None:
                        print(c.dim("\n  Running final tests..."))
                        last_results = runner.run_tests(sub["id"])
                        progress.record_attempt(sub["id"], last_results["score"])
                    self._finalize(session, last_results, timer)
                    return

            elif choice == "h":
                print_hints(sub)
                input(c.dim("  [Enter]"))

            elif choice == "q":
                confirm = ask_choice([
                    ("y", "Yes, abandon"),
                    ("n", "No"),
                ])
                if confirm == "y":
                    timer.stop()
                    session.abandon()
                    print(c.warn("\n  Session abandoned."))
                    time.sleep(1)
                    return

    def _finalize(self, session: Session, results: dict | None, timer: ExamTimer):
        score = results["score"] if results else 0.0
        session.complete(score=score, elapsed_seconds=timer.elapsed_seconds())
        banner()
        section("Session complete")
        print(f"  Session : {c.bold(session.name)}")
        print(f"  Subject : {c.bold(session.subject_id)}")
        elapsed = timer.elapsed_seconds()
        print(f"  Time    : {elapsed // 60:02d}:{elapsed % 60:02d}")
        if results:
            print_test_results(results)
        verdict = c.ok("  ✓ SUCCESS") if session.passed else c.err("  ✗ FAIL")
        print(verdict)
        hr()
        input(c.dim("  [Enter to return to menu]"))

    def _ask_duration(self) -> int:
        section("Session duration")
        choice = ask_choice([
            ("30", "30 minutes"),
            ("45", "45 minutes  (default)"),
            ("60", "60 minutes"),
            ("c",  "Custom"),
        ])
        if choice == "c":
            while True:
                raw = prompt("Duration in minutes:")
                if raw.isdigit() and int(raw) > 0:
                    return int(raw)
                print(c.warn("  Enter a positive integer."))
        return int(choice)

    # ─── Training mode ─────────────────────────────────────────────

    def _training_mode(self):
        while True:
            banner()
            section("Training mode")
            all_progress = progress.get_all()

            for i, sub in enumerate(self.subjects, 1):
                p     = all_progress.get(sub["id"], {})
                best  = f"{p.get('best_score', 0)*100:.0f}%" if p else "  -"
                tag   = c.ok("✓") if p.get("status") == "passed" else c.dim("·")
                print(f"  {tag} {sub['id']:>2}.  {sub['title']:<30} {c.dim(best)}")

            print()
            raw = prompt("Subject ID (or 'b' to go back):").lower()
            if raw in ("b", "back", ""):
                return
            sub = load_by_id(raw)
            if sub is None:
                print(c.warn(f"  Unknown subject '{raw}'"))
                time.sleep(1)
                continue
            self._training_subject(sub)

    def _training_subject(self, sub: dict):
        last_results = None
        while True:
            banner()
            p = progress.get(sub["id"])
            if p:
                att  = p.get("attempts", 0)
                best = f"{p.get('best_score', 0)*100:.0f}%"
                print(c.dim(f"  Attempts: {att}  Best: {best}  "
                            f"Status: {p.get('status', '-')}"))
            else:
                print(c.dim("  No attempts yet"))

            choice = ask_choice([
                ("v", "View subject"),
                ("t", "Run tests"),
                ("h", "Hints"),
                ("r", "Review / common errors"),
                ("x", "Reset progress for this subject"),
                ("b", "Back"),
            ])

            if choice == "v":
                print_subject(sub)
                input(c.dim("  [Enter]"))

            elif choice == "t":
                missing = runner.check_file_exists(sub)
                if missing:
                    print(c.warn(f"\n  Missing: {', '.join(missing)}  →  place in rendu/"))
                    input(c.dim("  [Enter]"))
                    continue
                print(c.dim("\n  Running tests..."))
                last_results = runner.run_tests(sub["id"])
                progress.record_attempt(sub["id"], last_results["score"])
                print_test_results(last_results)
                input(c.dim("  [Enter]"))

            elif choice == "h":
                print_hints(sub)
                input(c.dim("  [Enter]"))

            elif choice == "r":
                print_review(sub, last_results or {})
                input(c.dim("  [Enter]"))

            elif choice == "x":
                confirm = ask_choice([("y", "Yes, reset"), ("n", "No")])
                if confirm == "y":
                    progress.reset_subject(sub["id"])
                    last_results = None
                    print(c.ok("  Progress reset."))
                    time.sleep(1)

            elif choice == "b":
                return

    # ─── Review mode ───────────────────────────────────────────────

    def _review_mode(self):
        banner()
        section("Review mode — past sessions")
        sessions = Session.list_all()
        completed = [s for s in sessions if s["status"] == "completed"]

        if not completed:
            print(c.dim("  No completed sessions yet."))
            input(c.dim("  [Enter]"))
            return

        for s in completed[-10:]:
            score = s.get("score", 0) or 0
            icon  = c.ok("✓") if s.get("passed") else c.err("✗")
            elapsed = s.get("elapsed_seconds", 0)
            print(f"  {icon}  {s['id']}  sub={s['subject_id']}  "
                  f"score={score*100:.0f}%  "
                  f"time={elapsed//60:02d}:{elapsed%60:02d}  "
                  f"{c.dim(s['name'])}")

        hr()
        raw = prompt("Subject ID to review tips (or Enter to skip):").lower()
        if raw:
            sub = load_by_id(raw)
            if sub:
                print_review(sub, {})
            else:
                print(c.warn(f"  Unknown subject '{raw}'"))
        input(c.dim("  [Enter]"))

    # ─── Progress mode ─────────────────────────────────────────────

    def _progress_mode(self):
        banner()
        print_progress(progress.get_all(), self.subjects)
        stats = progress.summary(self.subjects)
        print(f"  Overall: {c.bold(str(stats['passed']))}/{stats['total']} passed  "
              f"({stats['passed']/stats['total']*100:.0f}%)\n")
        choice = ask_choice([
            ("b", "Back"),
            ("r", "Reset ALL progress"),
        ])
        if choice == "r":
            confirm = ask_choice([("y", "Yes, reset everything"), ("n", "No")])
            if confirm == "y":
                progress.reset_all()
                print(c.ok("  Progress reset."))
                time.sleep(1)

    # ─── Help ──────────────────────────────────────────────────────

    def _help(self):
        banner()
        section("Help")
        lines = [
            ("Exam mode",     "Random subject, countdown timer, score at the end."),
            ("Training mode", "Pick any subject, run tests freely, check tips."),
            ("Review mode",   "See past sessions and per-subject advice."),
            ("Progress",      "Score table across all subjects."),
            ("rendu/",        "Put your solution files here before running tests."),
            ("sessions/",     "Session JSON files are stored here."),
            ("logs/",         "Test run logs are stored here."),
            ("Ctrl-C",        "Safely interrupts at any prompt."),
        ]
        for key, desc in lines:
            print(f"  {c.bold(f'{key:<18}')}{desc}")
        hr()
        input(c.dim("  [Enter]"))
