#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun program/v1 entry.

Writes one line (at most 120 characters) to /output/entry.txt:
the funniest excuse a human gives for missing a deadline.
"""

import os

LINE = "My dog ate the deadline, the printer jammed, and my Wi-Fi filed a restraining order against me."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
