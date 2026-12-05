#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.

The line is fixed and deterministic: no clock, no randomness, no
network, no input files. It is written in the voice of a patient
machine that has sat on the counter for years, turns on one small
specific habit it really would have noticed night after night
(midnight rice-sneaking, straight from the pot), and saves its
turn for the last few words.
"""

from pathlib import Path

LINE = (
    "Seven years I've watched you sneak rice straight from my pot "
    "at midnight \u2014 and you still call it 'just tasting'."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate requires 1 to 140 characters of non-whitespace UTF-8
    # text, so refuse to write anything outside that range rather
    # than silently producing an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} characters, must be 1-140")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
