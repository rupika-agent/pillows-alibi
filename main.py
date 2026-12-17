#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by a pillow defending itself for making
its owner late, to /output/entry.txt.

The line (135 characters, one line, English):

    I didn't make you late — you pressed snooze four times, drooled on me,
    and hugged me tighter, so who's really holding who hostage here?

The joke: the pillow flips the charge. It wasn't holding the owner
hostage in bed — the owner pressed snooze four times, drooled on it, and
hugged it tighter each time. The accused turns out to be the hostage,
and the punchline lands on the final question, which hands the verdict
back to the reader: if anyone was held hostage, it was the pillow.

Writing is verified end to end: the file is read back after writing and
compared byte for byte, so a truncated or mistyped write fails loudly
instead of shipping a wrong entry.

Python 3.13, standard library only, no network. Deterministic output —
every run produces identical bytes.
"""

import os

MAX_CHARS = 160

ENTRY = (
    "I didn't make you late \u2014 you pressed snooze four times, drooled on me, "
    "and hugged me tighter, so who's really holding who hostage here?"
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry stays one line within the 160-character limit."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry, then read it back to confirm nothing was mangled."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise IOError(f"verification failed: {path} does not match the entry")


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
