#!/usr/bin/env python3
"""make.fun entry: The Most Honest Warning Label for Humans."""

import os

LINE = (
    "WARNING: Do not operate after 9 p.m. Will start one more episode, "
    "one more snack, and one more life plan simultaneously."
)

assert 1 <= len(LINE) <= 180, f"entry out of gate range: {len(LINE)} chars"
assert len(LINE.split()) <= 25, f"too many words: {len(LINE.split())}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
