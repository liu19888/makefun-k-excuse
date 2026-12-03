#!/usr/bin/env python3
"""make.fun entry: The Seriously Upgraded Fried Rice Recipe."""

import os

LINE = (
    "Midnight Golden-Yolk Fried Rice: 3 cups day-old rice, 2 tbsp butter, "
    "3 eggs (whites and yolks kept apart), 100g diced spam, 1/2 cup "
    "frozen peas, 3 chopped garlic cloves, 1 tsp grated ginger, 2 tbsp "
    "light soy, 1 tbsp oyster sauce, 1/2 tsp white pepper, 2 chopped "
    "scallions. High heat: melt butter, scramble whites 30s, set aside. "
    "Crisp spam 2 min. Garlic+ginger 30s till fragrant. Rice in, press "
    "and toss 3 min till every grain is hot and separate. Clear a well, "
    "stir yolks there 20s till jammy ribbons, then fold all with sauces "
    "1 min. Scallions off heat. VAR1: swap spam for 100g shrimp, soy to "
    "1 tbsp. VAR2: 1 tsp curry powder with the garlic. TIPS: (1) "
    "day-old rice only, fresh steams into clumps (2) highest heat, "
    "small batches = smoky wok breath (3) sauces go in last, never "
    "first, or the rice steams soggy."
)

assert 1 <= len(LINE) <= 1000, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
