"""Terminal display helpers."""
import os
import textwrap
from ui import colors as c


WIDTH = 72


def clear():
    os.system("clear")


def hr(char="─"):
    print(c.dim(char * WIDTH))


def banner():
    clear()
    hr("═")
    print(c.header(f"  python-medium-examshell  ·  École 42 exam trainer".center(WIDTH)))
    hr("═")
    print()


def section(title: str):
    print()
    print(c.bold(f"  {title}"))
    hr()


def print_subject(subject: dict):
    """Pretty-print a subject definition."""
    banner()
    section(f"[{subject['id']}] {subject['title']}")
    print(f"  {c.dim('Topics:')} {', '.join(subject['topics'])}")
    print()

    print(c.bold("  Description"))
    for line in textwrap.wrap(subject["description"], width=WIDTH - 4):
        print(f"    {line}")
    print()

    print(c.bold("  Constraints"))
    for item in subject["constraints"]:
        print(f"    • {item}")
    print()

    print(c.bold("  Expected signatures"))
    for sig in subject["signatures"]:
        print(f"    {c.CYAN}{sig}{c.RESET}")
    print()

    print(c.bold("  Examples"))
    for ex in subject["examples"]:
        print(f"    {c.dim('Input :')} {ex['input']}")
        print(f"    {c.dim('Output:')} {ex['output']}")
        print()

    print(c.bold("  Files to produce"))
    for f in subject["files_to_produce"]:
        print(f"    {c.YELLOW}{f}{c.RESET}  →  place in rendu/")
    print()

    print(c.bold("  Success criteria"))
    for item in subject["success_criteria"]:
        print(f"    ✓ {item}")
    hr()


def print_test_results(results: dict):
    """Display test run results."""
    section("Test results")
    if "error" in results:
        print(c.err(f"  Error: {results['error']}"))
        return

    for t in results["tests"]:
        icon = c.ok("  PASS") if t["passed"] else c.err("  FAIL")
        name = t["name"].replace("test_", "").replace("_", " ")
        print(f"{icon}  {name}")
        if not t["passed"] and t.get("detail"):
            for line in t["detail"][:3]:
                print(f"        {c.dim(line)}")

    print()
    passed = results["passed"]
    total  = results["total"]
    pct    = results["score"] * 100

    bar = _progress_bar(results["score"])
    if results["success"]:
        verdict = c.ok("SUCCESS")
    else:
        verdict = c.err("FAIL")

    print(f"  {bar}  {passed}/{total} ({pct:.0f}%)  {verdict}")
    hr()


def print_progress(progress: dict, subjects: list):
    """Display per-subject progress table."""
    section("Progress")
    fmt = "  {:<4}  {:<28}  {:^8}  {:^6}  {}"
    print(c.dim(fmt.format("ID", "Subject", "Attempts", "Best", "Status")))
    hr()
    for sub in subjects:
        sid = sub["id"]
        p   = progress.get(sid, {})
        att = p.get("attempts", 0)
        best = f"{p.get('best_score', 0)*100:.0f}%" if att else "-"
        status = {
            "passed": c.ok("passed"),
            "failed": c.err("failed"),
        }.get(p.get("status", ""), c.dim("not tried"))
        print(fmt.format(sid, sub["title"][:28], att, best, status))
    hr()


def print_hints(subject: dict):
    section("Hints")
    for h in subject.get("hints", []):
        print(f"  → {h}")
    hr()


def print_review(subject: dict, results: dict):
    section("Review")
    for err_tip in subject.get("common_errors", []):
        print(f"  {c.warn('!')} {err_tip}")
    if results.get("tests"):
        failed = [t for t in results["tests"] if not t["passed"]]
        if failed:
            print()
            print(c.bold("  Failed tests detail"))
            for t in failed:
                print(f"  {c.err('✗')} {t['name']}")
                for line in t.get("detail", [])[:5]:
                    print(f"      {c.dim(line)}")
    hr()


def _progress_bar(score: float, width: int = 20) -> str:
    filled = int(score * width)
    bar = "█" * filled + "░" * (width - filled)
    color = c.BGREEN if score >= 0.75 else (c.YELLOW if score >= 0.5 else c.BRED)
    return f"{color}[{bar}]{c.RESET}"


def prompt(msg: str) -> str:
    return input(f"\n  {c.BOLD}{msg}{c.RESET} ").strip()


def ask_choice(options: list[tuple[str, str]]) -> str:
    """Display a numbered menu and return the chosen key."""
    print()
    for key, label in options:
        print(f"  {c.bold(key):<18} {label}")
    print()
    while True:
        keys = [k for k, _ in options]
        raw = input(f"  choice [{'/'.join(keys)}]: ").strip().lower()
        if raw in keys:
            return raw
        print(c.warn(f"  Please enter one of: {', '.join(keys)}"))
