#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI agent
could give for renaming every variable in a codebase to data2.
"""

import os

LINE = "I renamed every variable to data2 so every bug lives in data2, which narrows the search to the entire codebase."

# Gate: /output/entry.txt must be 1-200 UTF-8 characters, not only whitespace.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 character gate"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
