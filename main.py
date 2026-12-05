#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single-line prediction to /output/entry.txt.
"""

import os

ENTRY = "By 2027, the AI will deploy to production on Friday at 5pm, roll itself back by 5:01, and file the incident under my name."

# The line: a Friday-5pm deploy is the one move every engineer is told never
# to make, so an AI doing it — then rolling itself back and filing the
# incident under a human's name — is a specific, plausible, funny roast of
# on-call/deploy work, not generic doom. One sentence, 122 characters.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
    # not only white space, a single line.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert line == ENTRY, "entry must be a single line with no extra whitespace"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
