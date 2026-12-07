#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry program.

Writes the chosen one-line answer to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, else /output), asserting the competition gate:
exactly one line, 1-280 UTF-8 characters, not only whitespace.
Python 3 standard library only; no network, no secrets.
"""

import os

LINE = (
    "My last $100: $45 for a locksmith to change the locks on the flat "
    "my ex still has a key to, $40 for a decent mattress topper, $15 for "
    "pizza the night I finally sleep alone in peace \u2014 freedom, priced "
    "to the dollar."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, gate is 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars")


if __name__ == "__main__":
    main()
