#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Deterministic, no network, no randomness.
"""

import os

REVIEW = (
    "Four stars: the Earthrise view alone is worth the trip, "
    "the soup drifts in slow orbit around the spoon, "
    "the waiter floats off mid-order, "
    "and the bill lands harder than the gravity ever did."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    # Write the sentence exactly, with no trailing newline, so the
    # file holds precisely the judged text and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
