"""The Houseplant's Complaint, One Line.

Writes one line to /output/entry.txt: a text message from a thirsty
houseplant to its owner after a week without water, in the plant's own
voice. Pure standard library, deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "Seven days without water and my leaves have started licking "
    "condensation off the window like a stray nobody feeds."
)

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
