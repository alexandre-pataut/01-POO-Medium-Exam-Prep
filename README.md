# python-medium-examshell

A local exam trainer for the **Python Medium** evaluation at École 42.  
No internet required. Pure Python 3.11+. No external dependencies.

---

## Quick start

```bash
cd python-medium-examshell
python3 main.py          # or: make run
```

---

## Requirements

- Python 3.11 or later (uses `X | Y` type union syntax)
- macOS, Linux, or WSL
- No pip install needed

---

## Structure

```
python-medium-examshell/
│
├── main.py               Entry point
├── config.py             All paths and constants
├── Makefile              make run / make test / make clean
│
├── core/
│   ├── session.py        Session lifecycle (create, save, complete, abandon)
│   ├── timer.py          Countdown timer (background thread)
│   ├── runner.py         Test runner (subprocess, parses unittest output)
│   └── progress.py       Per-subject score history
│
├── ui/
│   ├── colors.py         ANSI color helpers
│   ├── display.py        All print functions (subject, results, progress)
│   └── menu.py           All menu loops (main, exam, training, review)
│
├── subjects/
│   ├── loader.py         JSON subject loader and validator
│   └── data/             12 subject JSON files
│
├── tests/
│   ├── subjects/         One test file per subject (imports from rendu/)
│   └── unit/             Tests for session, loader, progress modules
│
├── rendu/                ← PUT YOUR SOLUTION FILES HERE
├── sessions/             Session JSON files (auto-created)
└── logs/                 Reserved for future log output
```

---

## Modes

### Exam mode
- A random subject is assigned
- A countdown timer starts (30 / 45 / 60 min or custom)
- You code your solution in `rendu/`
- Run tests at any time with `t`
- Submit with `s` — score and verdict shown
- Session is saved in `sessions/`

### Training mode
- Browse all 12 subjects freely
- Run tests as many times as you want
- View hints and common errors after each attempt
- Reset progress per subject or globally

### Review mode
- See history of past completed sessions
- View tips for any subject

### Progress
- Table showing attempts, best score, pass/fail for each subject

---

## Workflow for a subject

1. Run `python3 main.py`
2. Choose **Training** (or **Exam**)
3. Read the subject
4. Create your solution file in `rendu/`  
   e.g. for subject 01: `rendu/stack.py`
5. Come back, press `t` to run tests
6. Iterate until all tests pass

---

## Subjects (12 total)

| ID | Title            | Topics                                      |
|----|------------------|---------------------------------------------|
| 01 | Stack            | classes, dunder methods, data structures    |
| 02 | Linked List      | classes, pointers, dunder methods           |
| 03 | Binary Search    | algorithms, recursion, complexity           |
| 04 | Matrix           | classes, 2D arrays, dunder methods          |
| 05 | RPN Calculator   | parsing, stack, algorithms                  |
| 06 | Roman Numbers    | parsing, dictionaries, algorithms           |
| 07 | Animal Kingdom   | inheritance, ABC, polymorphism              |
| 08 | Bank Account     | classes, exceptions, history                |
| 09 | Word Frequency   | dicts, sorting, string manipulation         |
| 10 | Fibonacci        | recursion, memoization, generators          |
| 11 | CSV Parser       | parsing, file I/O, state machine            |
| 12 | Decorators       | higher-order functions, closures, functools |

---

## Running tests manually

```bash
# Shell unit tests (no rendu/ needed)
make test

# All subject tests (requires rendu/ files)
make test-subjects

# Single subject test
python3 -m unittest tests/subjects/test_01_stack.py -v

# Reset progress
make reset
```

---

## Adding a new subject

1. Create `subjects/data/NN_my_subject.json` following the existing format
2. Create `tests/subjects/test_NN_my_subject.py`
3. That's it — the loader auto-discovers all JSON files in `subjects/data/`

JSON subject format:
```json
{
  "id": "13",
  "title": "My Subject",
  "topics": ["..."],
  "description": "...",
  "constraints": ["..."],
  "examples": [{"input": "...", "output": "..."}],
  "signatures": ["def my_func(x: int) -> str"],
  "success_criteria": ["..."],
  "files_to_produce": ["my_file.py"],
  "hints": ["..."],
  "common_errors": ["..."],
  "time_limit_minutes": 40
}
```

---

## Export sessions

Sessions are plain JSON files in `sessions/`. Copy or share them freely.

```bash
ls sessions/
cat sessions/20241215_143022.json
```

---

## Architecture notes

- **No external deps**: only stdlib. `re`, `json`, `threading`, `subprocess`, `abc`, `unittest`.
- **Test isolation**: subject tests run via `subprocess` so rendu/ failures never crash the shell.
- **Timer**: runs in a daemon thread; the main thread polls it between menu interactions.
- **Progress**: stored in `sessions/progress.json`, one dict keyed by subject ID.
- **Session lock**: an `active.json` pointer prevents starting two sessions simultaneously.
- **Colors**: degrade gracefully — disabled automatically when stdout is not a TTY.
