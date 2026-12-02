#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — writes the entry line to /output/entry.txt.

The line is a single sentence (99 characters) pitched at a vampire who
has survived centuries of dawn and now has a school run to make: the
ancestors feared the sun, he fears being late, and SPF 50 is what lets
him have daylight without the dying.
"""

from pathlib import Path

LINE = "Your ancestors feared the dawn. You fear missing the school run. SPF 50: daylight, minus the dying."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError("entry line must be 1-199 non-whitespace characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
