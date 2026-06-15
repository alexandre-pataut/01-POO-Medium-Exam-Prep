.PHONY: run test test-unit test-subjects clean reset help

PYTHON = python3
PROJ   = python-medium-examshell

run:
	@$(PYTHON) main.py

test:
	@echo "=== Unit tests (shell internals) ==="
	@$(PYTHON) -m unittest discover -s tests/unit -p "test_*.py" -v
	@echo ""
	@echo "=== Loader / subject data integrity ==="
	@$(PYTHON) -m unittest tests.unit.test_loader -v

test-unit:
	@$(PYTHON) -m unittest discover -s tests/unit -p "test_*.py" -v

test-subjects:
	@echo "Running all subject tests against rendu/"
	@$(PYTHON) -m unittest discover -s tests/subjects -p "test_*.py" -v

clean:
	@find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	@find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "Cleaned."

reset:
	@rm -f sessions/progress.json sessions/active.json
	@echo "Progress and active session reset."

help:
	@echo ""
	@echo "  make run           — start the exam shell"
	@echo "  make test          — run all shell unit tests"
	@echo "  make test-subjects — run all subject tests (needs rendu/ files)"
	@echo "  make clean         — remove __pycache__ files"
	@echo "  make reset         — clear progress and active session"
	@echo ""
