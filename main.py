#!/usr/bin/env python3
"""python-medium-examshell — entry point."""

import sys
import os

# Ensure project root is on path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.menu import Menu


def main():
    try:
        Menu().run()
    except KeyboardInterrupt:
        print("\nInterrupted. Bye.")
        sys.exit(0)


if __name__ == "__main__":
    main()
