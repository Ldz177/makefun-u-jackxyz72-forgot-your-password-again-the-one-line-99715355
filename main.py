#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes the single entry line to /output/entry.txt (the gate reads that file:
UTF-8, 1-140 characters, not only whitespace) and also prints it.

Final line: 113 characters (compressed from the 126-character first draft;
scorer 78). See candidates.md for the selection record.
"""

import os

LINE = (
    "Marcus in IT made reset #3 this month recurring: "
    "'Weekly Reset With Dave, Fri 9:00,' manager a required attendee."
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
