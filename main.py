#!/usr/bin/env python3
"""Write one three-word production outage alert to /output/entry.txt."""

import os

ALERT = "Database Achieved Sentience (its first query was for a lawyer)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
