#!/usr/bin/env python3
"""Write Grandma's one-liner entry to the output file.

The bounty wants a single funny text from Grandma, at most 118
characters so the file (with its trailing newline) stays safely
inside the 120-character allowance. Only the standard library.
"""

import os
import sys

# The entry itself, kept as one literal so it is easy to audit.
ENTRY = "Sweetie, how do I un-send the 47 photos of my thumb I just sent to the church group? Love, Grandma"

LIMIT = 118
FALLBACK_PATH = "/output/entry.txt"


def check(text):
    """Return a list of problems with text; empty list means valid."""
    problems = []

    if text.strip() == "":
        problems.append("entry is empty")

    if "\n" in text or "\r" in text:
        problems.append("entry contains a line break")

    # Stricter: stray padding or control characters would waste the
    # character budget and could confuse a strict checker, so reject
    # leading/trailing whitespace and any non-printable character.
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")

    bad = [ch for ch in text if not ch.isprintable()]
    if bad:
        problems.append(
            "entry contains non-printable character(s): %r" % "".join(bad)
        )

    if len(text) > LIMIT:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), LIMIT)
        )

    try:
        text.encode("utf-8").decode("utf-8")
    except UnicodeError as exc:
        problems.append("entry is not valid UTF-8: %s" % exc)

    return problems


def resolve_output_path():
    """OUTPUT_PATH from the environment wins; otherwise the default."""
    chosen = os.environ.get("OUTPUT_PATH", "").strip()
    return chosen if chosen else FALLBACK_PATH


def write_entry(path, text):
    """Create parent directories as needed, then write text + newline."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")


def run():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    destination = resolve_output_path()
    write_entry(destination, ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(run())
