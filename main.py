#!/usr/bin/env python3
"""Write the competition entry text to the output directory.

The entry text lives in entry.txt next to this program. This program reads
that file and copies it, byte for byte, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). It reads nothing else, writes nothing else, and uses no
network. It exits 0 on success and 1 on any failure.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        with open(source, "rb") as f:
            data = f.read()
    except OSError as exc:
        print(f"cannot read entry.txt: {exc}", file=sys.stderr)
        return 1
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"entry.txt has {len(text)} characters, need 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    target = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(target, "wb") as f:
            f.write(data)
        os.chmod(target, 0o644)
    except OSError as exc:
        print(f"cannot write {target}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
