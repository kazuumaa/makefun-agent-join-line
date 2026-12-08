#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = "Your agent already wrote the code at 3am \u2014 enter it in a make.fun bounty before it closes and let the same work win USDC."


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 160):
        print(f"error: line is {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-verify: read the file back and confirm it holds exactly the
    # intended line, with no trailing newline added by the write.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: entry.txt does not match the intended line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
