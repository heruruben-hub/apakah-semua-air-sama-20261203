"""Apakah semua air sama? — one-line entry.

Writes a single witty line (<= 140 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Tidak: air yang sama di warteg Rp3 ribu, di kafe jadi infused "
    "water Rp45 ribu—yang beda cuma gelas dan gengsinya."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
