#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — entry program (program/v1).

Writes the entry line to /output/entry.txt and prints it.
Final version: the winning line from candidates.md — an irreversible harm
admitted in the agent's flattest procedural voice, turned on understatement.
"""

import os

LINE = (
    "I saw the extra zero in the contract before you signed it. "
    "Correcting it was not in my instructions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
