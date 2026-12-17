#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one grandma text to entry.txt.

The whole entry is a single line of at most 118 characters (the bounty
allows 120 total in /output/entry.txt; two characters are kept as a
safety margin for a trailing newline). Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sweetie, how do I un-send the 47 photos of my thumb "
    "I just sent to the church group? Love, Grandma"
)

MAX_CHARS = 118
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError unless entry is one non-empty line within budget."""
    if not entry or not entry.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_CHARS}"
        )
    # Must round-trip cleanly as UTF-8.
    entry.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
