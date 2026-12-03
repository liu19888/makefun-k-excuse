#!/usr/bin/env python3
"""make.fun entry: The One Percent Excuse — a dying laptop's last words."""

import os

LINE = (
    "I know I'm at one percent, but I refuse to die with 47 Safari tabs "
    "open. A laptop's last words should be dignified, like a soldier's. "
    "Tell my charger I tried. Tell my charger... nothing. He never tried."
)

assert len(LINE) <= 280, f"entry too long: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
