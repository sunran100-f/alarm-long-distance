#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.

Writes the entry text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os

ENTRY = "Sorry, my alarm and I are in a long-distance relationship: it screams, I pretend not to hear."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
