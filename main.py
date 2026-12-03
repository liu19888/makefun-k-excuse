#!/usr/bin/env python3
"""make.fun entry: Drama Queen Houseplant."""

import os

LINE = (
    "I watched you water the fake plant. Yes, I SAW. Enjoy its funeral, "
    "because I'm not decorating it."
)

assert 1 <= len(LINE) <= 140, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
