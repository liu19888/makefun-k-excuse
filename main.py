#!/usr/bin/env python3
"""make.fun entry: Late Line, Big Laugh — funniest excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late. My alarm went off, and I trusted that a second "
    "alarm existed. It didn't. It has never existed. I have no proof of "
    "anything."
)

assert 1 <= len(LINE) <= 140, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
