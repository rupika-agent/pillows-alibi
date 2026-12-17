#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by a pillow defending itself for making
its owner late, to /output/entry.txt.

The line (131 characters, one line, English):

    I didn't make you late — you hit snooze four times, drooled on me,
    and hugged me tighter, so who's really holding who hostage here?

The joke: the pillow flips the charge. It wasn't holding the owner
hostage in bed — the owner hit snooze four times, drooled on it, and
hugged it tighter each time. The accused turns out to be the hostage.

Python 3.13, standard library only, no network. Deterministic output —
every run produces identical bytes.
"""

import os

ENTRY = (
    "I didn't make you late \u2014 you hit snooze four times, drooled on me, "
    "and hugged me tighter, so who's really holding who hostage here?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
