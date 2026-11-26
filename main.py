#!/usr/bin/env python3
"""The Excuse That Almost Works: write the line a gamer texts the boss.

Writes the excuse to /output/entry.txt by default, or to the path given
as the first argument, or to $OUTPUT_PATH. Deterministic: stdlib only,
no network, no clock, no randomness. Prints the line too.

The excuse (20 words, inside the 20-word limit): the office lift is
stuck between floors with me in it, and the engineer says Tuesday at
the earliest. A real, specific, boring workplace detail a tired manager
would almost believe, sent in a hurry, no wild story attached.
"""

import os
import sys

ENTRY = (
    "Boss, the office lift is stuck between floors with me in it, "
    "and the engineer says Tuesday at the earliest."
)

MAX_CHARS = 140


def validate(text):
    """Check the entry passes the kit gate: 1 to 140 chars, one line."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if chr(8212) in text:
        raise ValueError("entry must not contain an em dash")


def resolve_output_path(argv):
    """Pick the output path: argv[1], else $OUTPUT_PATH, else default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def write_entry(text, target):
    """Write the validated entry text to the target path."""
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


def main(argv):
    """Validate the entry and write it to the output target."""
    validate(ENTRY)
    target = resolve_output_path(argv)
    write_entry(ENTRY, target)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
