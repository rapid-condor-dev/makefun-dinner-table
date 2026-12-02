#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

An unpopular food opinion built to start an argument: ice in red wine.
It attacks a snob rule everyone at the table has a stake in, lands its
turn in one sentence, and saves the punch for the end — the only honest
way to admit the bottle cost four dollars — and every guest who has
ever watered down a cheap red knows exactly which side they are on.
The program writes the line to /output/entry.txt, the file the sealed
gate reads: UTF-8, a single line of 1 to 180 characters.
"""

import os

LINE = (
    "Putting ice in red wine is not a crime, it's the only honest way "
    "to admit the bottle cost four dollars."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, "entry must be one line of 1 to 180 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
