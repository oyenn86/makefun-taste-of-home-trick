#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

One home recipe line: a named dish (martabak manis) and the one trick
that makes it taste like home. The program writes the line to
/output/entry.txt (no trailing newline) and prints it to stdout.

Python 3 standard library only; deterministic — the same bytes every run.
"""

ENTRY = (
    "Martabak manis: pour the batter into a screaming-hot pan, "
    "then kill the heat and let the bubbles set the honeycomb."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
