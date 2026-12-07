#!/usr/bin/env python3
"""Quantum One-Liner Sprint — entry 2.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
The line is a first-person joke about a quantum computer that tried living
as a classical machine for a week and came back: the turn is that it did not
miss being two things at once, it came back to being neither — the punchline
inverts the expected "both" into "neither".
"""

import os

LINE = "I tried being a classical computer for a week. I missed being two things at once, so I came back to being neither."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
