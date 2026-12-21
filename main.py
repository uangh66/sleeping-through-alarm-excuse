#!/usr/bin/env python3
"""Emit the oversleeping excuse to stdout and to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I hid my phone in my shoe across the room so I'd have to "
    "get up for the alarm. I woke at noon wearing the shoe."
)
MAX_FILE_CHARS = 140


def check_gate(text: str) -> None:
    """Reject anything outside the one-line, 1-140 character gate."""
    if text.strip() == "":
        raise ValueError("the excuse must not be blank")
    if text != text.strip():
        raise ValueError("the excuse must not carry outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on one line")
    file_chars = len(text) + 1  # the trailing newline counts too
    if file_chars < 1 or file_chars > MAX_FILE_CHARS:
        raise ValueError(f"entry file would be {file_chars} characters")


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    check_gate(EXCUSE)
    output_path().write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
