#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

A microwave that stopped heating but keeps spinning explains itself in
one line. Deterministic, stdlib only, no network, no clock, no input:
the program always writes the same single line to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

# The entry text, kept as one literal so nothing can drift.
EXCUSE = (
    "The food refused to absorb a single watt, "
    "so I gave it a scenic tour of the turntable instead."
)

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MIN_LEN = 1
MAX_LEN = 280


def prepare_entry() -> str:
    """Build the entry line and enforce the scorer's contract on it."""
    line = EXCUSE.strip()
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"entry length {len(line)} outside {MIN_LEN}-{MAX_LEN}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # must be valid UTF-8
    return line


def write_entry(line: str) -> int:
    """Write the line plus a trailing newline; return the char count."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    return len(line)


def main() -> int:
    count = write_entry(prepare_entry())
    print(f"wrote {count} chars to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
