#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty entry.

Writes the excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt when the environment variable is unset. The line is
checked against the bounty gate (1-140 characters, one sentence) before
anything is written.
"""

import os
import sys

ENTRY = "I finished it Tuesday, then spent three days deciding if 'finished' was too strong a word."


def check_gate(text):
    """Return True when the line passes the bounty gate."""
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not 1 <= len(text) <= 140:
        return False
    # Exactly one sentence: a single terminal period, no other periods.
    # The apostrophes around 'finished' are quotation marks, not sentence
    # boundaries, so they do not count.
    if text.count(".") != 1 or not text.endswith("."):
        return False
    return True


def main():
    if not check_gate(ENTRY):
        print("gate check failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
