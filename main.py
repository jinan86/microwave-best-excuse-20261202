#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one original one-line excuse a microwave gives when it stops
heating food but keeps spinning, to /output/entry.txt.

Deterministic: no network, no clock, no input, stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "The food refused to absorb a single watt, "
    "so I gave it a scenic tour of the turntable instead."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()

    # Sanity gate: the house scorer requires UTF-8 text of 1-280
    # characters, not only whitespace, on a single line.
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be valid UTF-8

    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
