#!/usr/bin/env python3
"""make.fun entry: Late Again: Funniest One-Line Excuse."""

import os

LINE = (
    "Sorry I'm late. My phone updated overnight and moved my alarm to "
    "a folder I now can't find. IT is looking into it."
)

assert 1 <= len(LINE) <= 159, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
