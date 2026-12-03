#!/usr/bin/env python3
"""make.fun entry: Sell Sunscreen to a Vampire."""

import os

LINE = (
    "This sunscreen has no garlic, no crosses, and a UV filter so strong "
    "you can finally watch the sunrise — from the beach, not the coffin."
)

assert 1 <= len(LINE) <= 199, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
