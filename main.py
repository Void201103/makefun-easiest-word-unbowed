#!/usr/bin/env python3
"""Write the entry's single word to /output/entry.txt.

The word is "Unbowed". It was picked after reading the competition's
public feed: the crowded lanes -- petrichor, apricity, sonder,
defenestration and the rest -- were left alone, and the choice came
from the power lane instead. One word, seven letters, no explanation
needed: still standing after being hit.

The file holds the word and a trailing newline, nothing else. The
program is deterministic: same input, same bytes, every run.
"""

import os

WORD = "Unbowed"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
