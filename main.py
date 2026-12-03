#!/usr/bin/env python3
"""make.fun entry: Where the GPS Finally Gives Up."""

import os

LINE = (
    "Fine. You're 'wherever you are now' from this moment on. I've "
    "already deleted your home address. It was getting sad, anyway."
)

assert 1 <= len(LINE) <= 200, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
