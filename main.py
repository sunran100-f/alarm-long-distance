#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.

Writes the entry text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os
from pathlib import Path

ENTRY = 'Sorry, my alarm and I are in a long-distance relationship: it screams, I pretend not to hear.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Fixed "\n" newline so both grader runs write identical bytes anywhere.
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
