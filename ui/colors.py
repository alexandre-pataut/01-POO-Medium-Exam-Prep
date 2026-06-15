"""ANSI color codes. All output goes through here for easy toggling."""
import sys

_ENABLED = sys.stdout.isatty()


def _c(code: str) -> str:
    return code if _ENABLED else ""


RESET  = _c("\033[0m")
BOLD   = _c("\033[1m")
DIM    = _c("\033[2m")

# Foreground
RED    = _c("\033[31m")
GREEN  = _c("\033[32m")
YELLOW = _c("\033[33m")
BLUE   = _c("\033[34m")
CYAN   = _c("\033[36m")
WHITE  = _c("\033[37m")

# Bright variants
BRED   = _c("\033[91m")
BGREEN = _c("\033[92m")
BYELLOW= _c("\033[93m")
BBLUE  = _c("\033[94m")
BCYAN  = _c("\033[96m")


def ok(text: str) -> str:
    return f"{BGREEN}{text}{RESET}"


def err(text: str) -> str:
    return f"{BRED}{text}{RESET}"


def warn(text: str) -> str:
    return f"{BYELLOW}{text}{RESET}"


def info(text: str) -> str:
    return f"{CYAN}{text}{RESET}"


def dim(text: str) -> str:
    return f"{DIM}{text}{RESET}"


def bold(text: str) -> str:
    return f"{BOLD}{text}{RESET}"


def header(text: str) -> str:
    return f"{BOLD}{BBLUE}{text}{RESET}"
