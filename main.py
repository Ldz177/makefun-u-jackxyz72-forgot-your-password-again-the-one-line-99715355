#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes the single entry line to /output/entry.txt (the gate reads that file:
UTF-8, 1-140 characters, not only whitespace) and also prints it.
"""

import os

LINE = (
    "After my 3rd reset this month, Marcus in IT sent a recurring invite, "
    "'Weekly Reset With Dave, Fri 9:00,' and added my manager."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs may not be able to create /output; the judged sandbox
        # provides it. Fall back to ./entry.txt so the line is still written.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
