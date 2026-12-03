#!/usr/bin/env python3
"""make.fun entry: Apakah semua air sama?"""

import os

LINE = "Sama, katanya. Coba tanya yang bayar Rp50.000 tiap bulan buat minum dari galon."

assert 1 <= len(LINE) <= 140, f"entry out of gate range: {len(LINE)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
