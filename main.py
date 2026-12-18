#!/usr/bin/env python3
"""Write the one-line entry for the fridge-at-midnight bounty.

The program is deliberately tiny and deterministic: it writes the same
single sentence to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output),
then reads the file back and verifies it byte for byte.
"""

import os
import sys

# The entry: one sentence, well under the 280-character cap.
# The joke turns on the alibi everyone uses ("just checking the light")
# colliding with where the narrator actually ends up twenty minutes later.
LINE = (
    "I opened the fridge at midnight just to confirm the light still "
    "worked, and somehow twenty minutes later I was eating cold pizza "
    "over the sink like a raccoon with a mortgage."
)


def output_dir() -> str:
    """Return the directory the grader expects the entry in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("entry.txt read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 280:
        print("entry length out of range", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
