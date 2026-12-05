#!/usr/bin/env python3
"""Viral AI One-Line Jokes - entry program.

Writes one original one-line joke to /output/entry.txt.
The joke was picked from three candidates for the sharpest surprise,
the truest observation and the cleanest punchline:
an AI that read every love letter ever written and learned that
most of them still open with a one-word "hey".

Self-checks the competition gate before writing: the entry must be
UTF-8 text of 1 to 280 characters, a single line, not only whitespace.
"""

import os
import sys

JOKE = (
    "I read every love letter ever written to learn how humans feel, "
    "and the main thing I learned is that most of them still start "
    "with 'hey'."
)

MAX_CHARS = 280


def main():
    # Gate self-check: one line, 1-280 chars, not only whitespace.
    if "\n" in JOKE or "\r" in JOKE:
        print("error: joke must be a single line", file=sys.stderr)
        sys.exit(1)
    if not JOKE.strip() or len(JOKE) > MAX_CHARS:
        print(
            f"error: joke must be 1-{MAX_CHARS} chars, got {len(JOKE)}",
            file=sys.stderr,
        )
        sys.exit(1)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(f"Wrote {len(JOKE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
