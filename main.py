#!/usr/bin/env python3
"""The Long Roast: Lawmakers and the File They Cannot Convert.

Writes one satirical sentence (<= 320 characters) to /output/entry.txt.
Deterministic: the entry is a fixed string, so every run produces
byte-identical output.
"""

import os

ENTRY = (
    "The senator who wrote the 400-page AI Safety Act just emailed his "
    "chief of staff a Word file with one line: 'Can you make this a PDF?'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 320, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip() == ENTRY, "entry must not start/end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the file on disk must be byte-identical to the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "self-check failed: /output/entry.txt != ENTRY"
    assert 1 <= len(written) <= 320, "self-check failed: length out of range"
    print(ENTRY)


if __name__ == "__main__":
    main()
