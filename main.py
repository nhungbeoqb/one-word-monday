#!/usr/bin/env python3
"""One Word for Monday — writes the single replacement word to /output/entry.txt.

The word is "Reweek": the day the week starts over. It reads as a name,
not a mood or a joke — brisk, two syllables, easy to say once and remember,
and it slides into any sentence Monday would go in ("See you Reweek",
"Reweek morning"). The shared story inside it is the one everyone knows:
the weekend ends and the week begins again.
"""

import os

WORD = "Reweek"


def main() -> None:
    # Gate guard: the entry must be one word, 1-20 characters, no spaces.
    assert 1 <= len(WORD) <= 20 and " " not in WORD and WORD.strip() == WORD
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
