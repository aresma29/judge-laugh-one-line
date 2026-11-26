#!/usr/bin/env python3
"""Print the entry line stored in entry.txt, byte for byte."""

import sys
from pathlib import Path


def main() -> int:
    # Resolve entry.txt next to this script so any cwd works.
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    text = entry_path.read_text(encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
