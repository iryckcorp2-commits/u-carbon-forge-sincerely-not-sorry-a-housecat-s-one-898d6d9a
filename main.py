#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes a single sentence - the apology a housecat gives after knocking a
full cup of coffee onto a keyboard, with no genuine regret anywhere in it -
to /output/entry.txt (UTF-8, 1-200 chars).
Stdlib only, deterministic: every run writes the same bytes.
"""

import os

LINE = "I sincerely apologise for tipping your coffee onto the keyboard, but the cup was squatting on the one warm spot I had already claimed, so really it was trespassing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
