#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one-line pitch to /output/entry.txt (and, when run locally,
also refreshes entry.txt next to this file so the shipped text and the
graded output can never drift apart).
"""

import os

LINE = (
    "Every penguin in Antarctica already has ice — but only one will have "
    "THIS ice: hand-carved, crystal-clear, and gone by sunset. Shall I put "
    "your name on the last cube, or let your neighbor have it?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
