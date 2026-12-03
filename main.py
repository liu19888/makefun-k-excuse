#!/usr/bin/env python3
"""make.fun entry: The Houseplant's Complaint, One Line."""

import os

LINE = "Your calendar has 'water the plants' every day. It's a notification, not a suggestion."

assert 1 <= len(LINE) <= 140, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
