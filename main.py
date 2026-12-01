#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 household object.

Writes one single-sentence, deadpan museum placard to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.
"""

import os

PLACARD = (
    "Robot vacuum cleaner, steel and plastic, c. 2026: a disc that mapped "
    "its owners' home, swallowed their charging cables, and was addressed "
    "by name, though the household manual insisted it was not a pet."
)


def main():
    # Hold the entry to the sealed gate: UTF-8, 1-280 characters, one
    # sentence, not only white space. Fail loudly rather than ship invalid.
    text = PLACARD.strip()
    assert 1 <= len(text) <= 280, f"placard is {len(text)} chars, gate is 1-280"
    assert text and not text.isspace()
    # "c." in "c. 2026" is an abbreviation, not a sentence break.
    body = text.replace("c. ", "")
    assert body.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
