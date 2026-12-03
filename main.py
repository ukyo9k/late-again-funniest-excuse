#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single original one-line excuse for being late to work to
/output/entry.txt. Python 3.13, standard library only, no network access,
and it reads nothing from outside this repository.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 a pigeon flew into my flat, stole my tie, "
    "and held it hostage until I negotiated a truce."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
