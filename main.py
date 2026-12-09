#!/usr/bin/env python3
"""Write the make.fun bounty entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

No dependencies. Writes exactly one line, no trailing newline.
"""

import os

ENTRY = "refactor: renamed `data` to `data2` across 214 files; the tests pass and I have learned nothing."

def main():
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
