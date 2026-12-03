#!/usr/bin/env python3
"""make.fun entry: Last Words at One Percent."""

import os

LINE = (
    "Don't look for me in the cloud. I'm going somewhere your screenshots "
    "can't follow. Delete my browser history. Please."
)

assert 1 <= len(LINE) <= 200, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
