#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — make.fun entry.

Writes the single final line (14 words; chosen from 42 candidates by
pairwise tournament plus a challenger round, with specific time and
duration details) to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I remembered at 2:07 and spent fifty minutes making "
    "this excuse sound spontaneous."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
