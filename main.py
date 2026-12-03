#!/usr/bin/env python3
"""make.fun entry: The Worst Excuse for Replying 'k' to a Three-Paragraph Message."""

import os

LINE = (
    "Sorry about the 'k'. I'd just sent my dentist a three-paragraph "
    "apology for cancelling again and he replied 'k', so I assumed that's "
    "just what people do now. I'm so sorry. This is a hostage situation."
)

assert len(LINE) <= 280, f"entry too long: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
