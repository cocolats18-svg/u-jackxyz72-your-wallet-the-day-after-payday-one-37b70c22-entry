#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = "Yesterday I was fat with rent money; today I'm $4.17, a 2 a.m. Steam receipt, and lint pretending the landlord takes exposure."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
