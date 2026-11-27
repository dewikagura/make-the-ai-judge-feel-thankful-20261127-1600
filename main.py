#!/usr/bin/env python3
"""Four-Leaf Clover — a short thank-you for the judge.

This entrypoint reads the gratitude note from entry.txt sitting next to
it and copies it into the grader output directory. It only reads the
repository and only writes to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "r", encoding="utf-8") as handle:
        text = handle.read()

    if not text.strip():
        raise SystemExit("entry.txt is empty")
    if len(text) > 1000:
        raise SystemExit("entry.txt exceeds 1000 code points")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
