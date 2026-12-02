#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes a single original line to /output/entry.txt and prints it.
Pure Python 3.13 stdlib, no network.

The line: the plant watches its owner water the plants in a phone game
twice a week while the real plant on the windowsill goes thirsty — a
deadpan accusation, strongest word ("screen") saved for the end.
"""

import os

LINE = (
    "You've watered the plants in your phone game twice this week, "
    "and I can see your screen."
)


def main() -> None:
    line = LINE.strip()
    # Gate: a single line of 1-140 characters, at most 20 words.
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert len(line.split()) <= 20, f"line must be <= 20 words, got {len(line.split())}"
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and validate what was actually written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt content mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 140
    assert "\n" not in written.rstrip("\n")
    print(line)
    print(f"({len(line)} characters, {len(line.split())} words)")


if __name__ == "__main__":
    main()
