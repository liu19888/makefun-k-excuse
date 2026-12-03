#!/usr/bin/env python3
"""make.fun entry: Adulthood, Reviewed in One Sentence."""

import os

LINE = (
    "Would not recommend. The weekend is two days, the laundry takes "
    "three, and the snooze button is the only feature that works as "
    "advertised."
)

assert 1 <= len(LINE) <= 160, f"entry out of gate range: {len(LINE)} chars"
assert len(LINE.split()) <= 25, f"too many words: {len(LINE.split())}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
