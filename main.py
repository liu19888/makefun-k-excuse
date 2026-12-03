#!/usr/bin/env python3
"""make.fun entry: One-Line Office Joke Laugh-Off."""

import os

LINE = (
    "HR said the new open-plan layout will boost 'spontaneous "
    "collaboration.' It has. I've spontaneously collaborated with three "
    "people's lunch choices today."
)

assert 1 <= len(LINE) <= 200, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
