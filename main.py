#!/usr/bin/env python3
"""Session-expired one-liner entry.

Writes a single rewritten "your session has expired, please log in
again" notice to /output/entry.txt. Deterministic, stdlib only, no
input, no network, no randomness.
"""

import os

# The joke is timed so the punchline lands on the final words: the
# opening sounds like the ordinary login notice, then the lost work is
# recast as an ex who has already moved on. The trailing newline in the
# file is not part of the line itself.
LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved "
    "work has already moved on, met someone new, and is doing just "
    "fine without you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
