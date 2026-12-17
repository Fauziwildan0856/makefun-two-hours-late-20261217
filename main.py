#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry writer.

Writes the excuse text to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies the
1-180 character gate before exiting 0.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm so sorry, I just woke up \u2014 there's a 10:03 coffee receipt "
    "in my pocket and no memory of buying it. Heading in now, ETA 10:40. "
    "The barista saw me before my boss did."
)
MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    payload = ENTRY + "\n"
    entry_path.write_text(payload, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    body = written.rstrip("\n")
    if body != body.strip() or any(ord(ch) < 32 for ch in body):
        print("error: entry body has stray whitespace or control characters",
              file=sys.stderr)
        return 1
    if written != payload:
        print("error: read-back does not match written entry", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        print(
            f"error: entry is {len(written)} characters, "
            f"gate is {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {entry_path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
