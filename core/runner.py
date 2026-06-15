"""Test runner — executes subject tests via subprocess for clean isolation."""
import glob
import os
import re
import subprocess
import sys

from config import RENDU_DIR, TESTS_DIR, BASE_DIR


def run_tests(subject_id: str) -> dict:
    """
    Find and run the test file for subject_id.
    Returns a results dict with keys: tests, passed, total, score, success, output.
    """
    pattern = os.path.join(TESTS_DIR, f"test_{subject_id}_*.py")
    matches = glob.glob(pattern)
    if not matches:
        pattern2 = os.path.join(TESTS_DIR, f"test_{subject_id.zfill(2)}_*.py")
        matches = glob.glob(pattern2)
    if not matches:
        return {
            "error":   f"No test file found for subject '{subject_id}' in {TESTS_DIR}",
            "tests":   [],
            "passed":  0,
            "total":   0,
            "score":   0.0,
            "success": False,
        }

    test_file = matches[0]

    env = os.environ.copy()
    env["EXAMSHELL_RENDU"] = RENDU_DIR
    env["EXAMSHELL_BASE"]  = BASE_DIR
    # Make sure rendu/ is importable
    env["PYTHONPATH"] = RENDU_DIR + os.pathsep + env.get("PYTHONPATH", "")

    proc = subprocess.run(
        [sys.executable, "-m", "unittest", os.path.basename(test_file), "-v"],
        cwd=TESTS_DIR,
        capture_output=True,
        text=True,
        env=env,
    )

    raw = proc.stderr + proc.stdout  # unittest writes to stderr with -v
    return _parse(raw, proc.returncode)


def _parse(raw: str, returncode: int) -> dict:
    tests   = []
    lines   = raw.splitlines()
    details = {}
    current = None

    for line in lines:
        # "test_something (module.Class) ... ok"
        m = re.match(r"^(test\S+)\s+\(.*?\)\s+\.\.\.\s+(.+)$", line)
        if m:
            name   = m.group(1)
            status = m.group(2).strip()
            passed = status in ("ok", "OK")
            tests.append({"name": name, "passed": passed, "detail": []})
            current = name
            continue

        # collect traceback/error lines between test entries
        if current and line.startswith("  ") and tests:
            tests[-1]["detail"].append(line.strip())

    # fallback: count from summary line "Ran X tests ... OK/FAIL"
    if not tests:
        ran_m = re.search(r"Ran (\d+) test", raw)
        total = int(ran_m.group(1)) if ran_m else 0
        passed_count = total if returncode == 0 else 0
        return {
            "tests":   [],
            "passed":  passed_count,
            "total":   total,
            "score":   passed_count / total if total else 0.0,
            "success": returncode == 0,
            "output":  raw,
        }

    passed = sum(1 for t in tests if t["passed"])
    total  = len(tests)
    return {
        "tests":   tests,
        "passed":  passed,
        "total":   total,
        "score":   passed / total if total else 0.0,
        "success": returncode == 0,
        "output":  raw,
    }


def check_file_exists(subject: dict) -> list[str]:
    """Return list of missing required files from rendu/."""
    missing = []
    for fname in subject.get("files_to_produce", []):
        path = os.path.join(RENDU_DIR, fname)
        if not os.path.exists(path):
            missing.append(fname)
    return missing
