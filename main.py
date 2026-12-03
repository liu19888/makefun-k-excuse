#!/usr/bin/env python3
"""make.fun entry: One Pound, One Perfect Banana Cake."""

import os

LINE = (
    "BANANA CAKE FOR PEOPLE WHO BOUGHT TOO MANY BANANAS. 1 lb (454g) "
    "each: flour, butter, sugar, eggs (8-9), very ripe bananas. Oven "
    "350F/175C, grease 9x13in. Cream butter+sugar 3 min pale. Eggs in "
    "one by one. Mash bananas, stir. Fold flour till just mixed. Pour, "
    "bake 45-55 min, skewer clean. Cool 20 min in pan. VAR1: cinnamon "
    "walnut. VAR2: cocoa swap. TIPS: (1) black-spotted bananas or don't "
    "bother-banana taste lives in the spots (2) overmix=dry crumb (3) "
    "cool in tin=even rise."
)

assert 1 <= len(LINE) <= 1000, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
