#!/usr/bin/env python3
"""make.fun entry: The Alarm Clock's Funniest Excuse."""

import os

LINE = "You had ONE job, and you gave it to me. Honestly, we both failed."

assert 1 <= len(LINE) <= 100, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
