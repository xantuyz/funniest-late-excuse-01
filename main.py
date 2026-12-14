#!/usr/bin/env python3
"""Write one late excuse to entry.txt in the output directory.

Output directory resolution, in order:
1. First command-line argument, if given.
2. The MAKEFUN_OUTPUT_DIR environment variable, if set.
3. /output.
"""

import os
import sys

ENTRY = (
    "I'm late because I held the door for one person, "
    "and by the twelfth I was unpaid staff."
)


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def check_entry(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    text.encode("ascii")  # raises if any character is not ASCII


def main():
    check_entry(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(target_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise IOError("entry.txt read-back does not match the entry text")


if __name__ == "__main__":
    main()
