#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — entry program.

Writes one home recipe line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The line names the dish (Mom's chicken
adobo) and its one trick: letting the soy-vinegar sauce sizzle and
catch on the pan for 30 seconds, then scraping the dark, garlicky
caramel back over the glossy chicken. The sensory detail (sizzle,
dark garlicky caramel, glossy chicken) carries the mouth-watering
read, the closing spoon-licking "quality control" lands the humour
inside the cooking itself, and the trick is one specific, doable
move with a countable time.

The text is fixed and deterministic. Before and after writing, it
is checked against the competition gate: UTF-8 text of 1-200
characters, a single line, not only whitespace.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "Mom's chicken adobo: let the soy-vinegar sauce sizzle and catch "
    "on the pan for 30 seconds, then scrape its dark, garlicky caramel "
    "over the glossy chicken \u2014 Dad licks the spoon: 'quality control.'"
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_problems(text: str) -> list[str]:
    """Return every way `text` breaks the gate; empty means it passes."""
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters; the gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry must not contain control characters")
    return problems


def main() -> int:
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    problems = gate_problems(saved)
    if problems:
        for problem in problems:
            print("gate on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
