#!/usr/bin/env python3
"""make.fun entry: One-Star Earth: An Alien's Verdict."""

import os

LINE = (
    "The 'all-inclusive' stay requires one star's worth of oxygen and a "
    "small fortune in rent, and the local transport runs on arguments. "
    "One star: the gift shop alone sells four hundred flags of the "
    "country you're already standing in."
)

assert 1 <= len(LINE) <= 250, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
