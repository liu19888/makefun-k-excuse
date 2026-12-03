#!/usr/bin/env python3
"""make.fun entry: The Midnight Toast Recipe Contest."""

import os

LINE = (
    "Campfire S'mores Toast: white bread, 1 tbsp butter, 1 tsp sugar, "
    "1/2 tsp cinnamon, one marshmallow. Butter both faces, toast in pan "
    "butter-side down on medium till golden. Flip, press marshmallow on, "
    "cover 60s till it slumps and scorches. Dust with cinnamon sugar. A "
    "campfire with no tent, no bugs, and a crunchy molten center."
)

assert 1 <= len(LINE) <= 600, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
