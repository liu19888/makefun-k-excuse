#!/usr/bin/env python3
"""make.fun entry: One Sentence, One Unpopular Truth."""

import os

LINE = (
    "Every 'let me know if that helps' in a work email means 'I am done "
    "thinking about this,' and everyone sending it knows it."
)

assert 1 <= len(LINE) <= 200, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
