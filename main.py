#!/usr/bin/env python3
"""One Word Monday entry.

Writes exactly one word summing up Monday to /output/entry.txt.
Chosen word: "reboot" — Monday as the week's system restart:
instantly recognisable, fresh against the obvious "tired"/"coffee",
and warm-witted rather than flat.
"""

import os

WORD = "reboot"
OUTPUT_PATH = "/output/entry.txt"


def validate(word):
    """Gate self-check: UTF-8 text, 1-16 chars, one word, not blank."""
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(word) <= 16):
        raise ValueError("entry must be 1-16 characters, got %d" % len(word))
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return word


def main():
    word = validate(WORD)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(word)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
