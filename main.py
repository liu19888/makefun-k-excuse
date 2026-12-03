#!/usr/bin/env python3
"""make.fun entry: The Worst Excuse for Replying 'k' to a Three-Paragraph Message."""

import os

LINE = (
    "Sorry for the 'k'. I'd just spent my whole emotional budget "
    "writing a three-paragraph apology to my dentist for cancelling again, "
    "and all I got back was 'k'."
)

assert len(LINE) <= 280, f"entry too long: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
