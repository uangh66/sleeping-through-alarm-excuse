#!/usr/bin/env python3
"""Print the sleeping-through-the-alarm excuse and write it to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry, I hid my phone in my shoe across the room so I'd have to "
    "get up for the alarm. I woke at noon wearing the shoe."
)


def validate(line: str) -> None:
    """Fail loudly if the entry leaves the 1-140 character gate."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The file adds a trailing newline, so keep the whole file in gate too.
    if not 1 <= len(line) + 1 <= 140:
        raise ValueError(f"entry file is {len(line) + 1} characters; gate is 1-140")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
