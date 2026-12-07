#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one brutally honest roast line to /output/entry.txt.

Winning line (96 chars, chosen by 32 blind duels — 7-0 round robin, 4-0
confirmation vs the two runners-up: the copy-paste "support group" line
and the N+1 "reading a book out loud" line):
  "Your test suite has 400 tests, 398 of them skipped, and the 2 that run
   check whether 1 equals 1."
Four beats — 400 tests, 398 skipped, 2 run, 1 equals 1 — closing on the
strongest beat. The numbers are the joke's exaggeration, not a claim
about any real codebase.
"""

import os
import sys

LINE = "Your test suite has 400 tests, 398 of them skipped, and the 2 that run check whether 1 equals 1."

MIN_CHARS = 1
MAX_CHARS = 180


def gate(line: str) -> None:
    """Enforce the sealed gate BEFORE any directory or file is touched."""
    if not isinstance(line, str):
        sys.stderr.write("gate: entry is not text\n")
        sys.exit(1)
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        sys.stderr.write(
            "gate: entry is %d chars, must be %d-%d\n"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
        sys.exit(1)
    if line.strip() == "":
        sys.stderr.write("gate: entry must not be only whitespace\n")
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.stderr.write("gate: entry must be a single line\n")
        sys.exit(1)
    line.encode("utf-8")  # raises on non-UTF-8; gate is UTF-8 text


def main() -> None:
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
