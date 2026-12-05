#!/usr/bin/env python3
"""Petrichor — one word for The Easiest Bounty in the World.

Petrichor is the scent of rain on dry earth: nine letters holding
weather, memory and relief in a single breath. It is beautiful,
strange enough to be fresh, and needs no explanation to land. This
program writes exactly that word to /output/entry.txt — nothing
before it, nothing after it, no trailing newline — so the file is
byte for byte the word itself. The gate wants UTF-8 text of 1 to
280 characters, not only white space, and exactly one word; the
checks below enforce all of that before anything is written.
"""

import hashlib
import re
import sys
from pathlib import Path

WORD = "Petrichor"

OUTPUT_PATH = Path("/output/entry.txt")

ONE_WORD = re.compile(r"^[A-Za-z]+$")
MIN_LENGTH = 1
MAX_LENGTH = 280


def check_word(word):
    """Refuse anything that is not exactly one word inside the gate.

    A single word here is letters only: no digits, punctuation or
    spaces, so a stray character can never slip into the entry.
    """
    if not MIN_LENGTH <= len(word) <= MAX_LENGTH:
        raise ValueError(
            "word must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(word))
        )
    if not ONE_WORD.match(word):
        raise ValueError("entry must be exactly one word of letters")
    word.encode("utf-8")


def build_entry(path):
    """Write the word byte for byte, then prove the file matches it."""
    check_word(WORD)
    data = WORD.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != hashlib.sha256(data).hexdigest():
        raise ValueError("entry file does not match the word byte for byte")
    return WORD


def main(argv):
    """Write Petrichor to /output/entry.txt (or the path given)."""
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    word = build_entry(target)
    sys.stdout.write(word + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
