#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one funny excuse for skipping the gym today to
/output/entry.txt (and prints it). One sentence, no setup needed.
"""

import os

MESSAGE = (
    "I can't go to the gym today — my dumbbells unionized overnight, "
    "and I'm not crossing their picket line just to do burpees."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert MESSAGE.strip(), "message must not be only whitespace"
    assert MESSAGE.count(".") + MESSAGE.count("!") + MESSAGE.count("?") <= 2, \
        "keep it to one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
