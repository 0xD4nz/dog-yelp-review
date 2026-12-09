#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review entry.

Writes a one-line Yelp review written by a dog about the vacuum cleaner
to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only white space.
"""

import os

SETUP = "The vacuum cleaner ate my favorite sock, screamed like a thunderstorm, and never said sorry."
PUNCHLINE = "1 star \u2014 would bark at again tomorrow."

REVIEW = SETUP + " " + PUNCHLINE


def main():
    # Gate: /output/entry.txt must be 1-200 UTF-8 chars, not only whitespace.
    assert 1 <= len(REVIEW) <= 200, len(REVIEW)
    assert REVIEW.strip(), "review must not be only whitespace"
    assert "\n" not in REVIEW, "review must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote /output/entry.txt ({len(REVIEW)} chars)")


if __name__ == "__main__":
    main()
