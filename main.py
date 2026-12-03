#!/usr/bin/env python3
"""make.fun entry: The Microwave's Best Excuse."""

import os

LINE = (
    "I rotated your dinner for two minutes. Not my fault you never asked "
    "what it was rotating towards. Warmth is a journey, not a guarantee."
)

assert 1 <= len(LINE) <= 280, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
