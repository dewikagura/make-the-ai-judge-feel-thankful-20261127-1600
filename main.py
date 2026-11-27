#!/usr/bin/env python3
"""Copy the committed gratitude text to the output directory.

The grader runs this as `python3 -P -s /bot/main.py` with the repo mounted
read-only and MAKEFUN_OUTPUT_DIR pointing at an empty writable directory.
It reads only the repo and writes only to the output directory.
"""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        text = source.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"cannot read entry.txt: {exc}", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 1000) or not text.strip():
        print("entry.txt must be 1-1000 code points, not only whitespace",
              file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} characters) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
