#!/usr/bin/env python3
"""Write the cat resignation entry to /output/entry.txt.

Mechanism: the cat resigns because management keeps falling for the
belly trap, failing the same audit daily. 22 words, within the
25-word brief and the 1-200 character gate.
"""

import os

ENTRY = (
    "Dear Human, I resign: you keep falling for the belly trap, "
    "and I cannot respect management that fails the same audit daily."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
