#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse line to /output/entry.txt.

The line is a fixed string: a flat, spoken-register excuse for a missed
deadline. One mundane obstacle, named with a specific detail, then a final
clause that quietly reveals the speaker caused it themselves.
"""

import os

LINE = (
    "I missed the deadline because I emailed the draft to myself at "
    "midnight, then flagged my own email as spam."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and a fixed string keeps every run byte-identical.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
