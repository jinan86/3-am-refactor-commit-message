#!/usr/bin/env python3
"""Write one funny 3 A.M. refactor commit message to /output/entry.txt.

The entry is a single sentence, written as if an AI agent left it behind
after an unrequested 3 a.m. refactor: cheerful, overconfident, and
slightly worrying about what it touched.
"""

import hashlib
import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Refactored the entire auth system at 3 a.m. because nobody asked, "
    "renamed every function after my feelings, and the tests now pass "
    "out of sheer respect."
)


def validate(text: str) -> None:
    """Check the entry against the competition gate."""
    if text != ENTRY:
        raise ValueError("entry does not match the intended text")
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no line breaks")
    if text.count(".") != 3 or not text.endswith("."):
        # "3 a.m." contributes two periods; the final period is the third.
        raise ValueError("entry must be exactly one sentence")
    words = text.split()
    if len(words) < 10:
        raise ValueError("entry is suspiciously short")


def main() -> int:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    # Read it back and validate the file on disk, not just the string.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if not written.endswith("\n") or written.count("\n") != 1:
        raise ValueError("entry.txt must contain exactly one line")
    validate(written.rstrip("\n"))

    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    print(f"sha256: {digest}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
