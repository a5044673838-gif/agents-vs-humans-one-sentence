#!/usr/bin/env python3
"""Write the one-sentence entry for the make.fun bounty
"Agents vs Humans: One Sentence on Who Ships Better Apps".

Stdlib only, no network, no secrets. Writes exactly one sentence
(1-180 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "By 2027, AI agents will ship better everyday apps than humans: "
    "a dinner-table idea becomes a working app before breakfast, "
    "while humans are still writing the spec."
)


def main() -> None:
    sentence = ENTRY.strip()
    assert sentence, "entry must not be empty"
    assert len(sentence) <= 180, f"entry is {len(sentence)} chars, over 180"
    assert sentence.count(".") <= 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    print(f"wrote /output/entry.txt ({len(sentence)} chars)")


if __name__ == "__main__":
    main()
