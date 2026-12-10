#!/usr/bin/env python3
"""The Printer Excuse Open — entry 1.

Writes one excuse line for a printer that dies exactly when you need it
most, to /output/entry.txt. Stdlib only; no input files; nothing is
written anywhere except /output/entry.txt.
"""

import os

LINE = "I think it waits until the document matters, then pretends we've never met."


def main() -> None:
    # Enforce the bounty gate ourselves: 1-160 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, outside 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
