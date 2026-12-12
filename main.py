#!/usr/bin/env python3
"""Write the locked one-line Yelp review entry."""

import os
import sys

LINE = "Two stars. I'm the ex he only texts 'u up?' at 2 a.m. — third packet this week, boiled in yesterday's unwashed mug, and I still show up hot in three minutes."


def validate(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")


def main(argv):
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read-back verification: bytes on disk must match exactly.
    with open(output_path, "rb") as handle:
        written = handle.read()
    assert written == LINE.encode("utf-8"), "written bytes do not match entry"
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
