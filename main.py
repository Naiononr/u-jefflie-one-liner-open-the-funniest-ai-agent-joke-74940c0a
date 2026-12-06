#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry generator.

Writes the single joke line to $OUTPUT_DIR/entry.txt with no trailing
newline. Python 3 standard library only.
"""

import os
import sys

LINE = "I asked my agent to double-check its work; it apologized, checked, and proudly found a second, entirely different wrong answer."


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"error: line is {len(LINE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
