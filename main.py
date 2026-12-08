#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2. Deterministic, offline,
stdlib only.
"""

import hashlib
import sys
from pathlib import Path

ENTRY = (
    "All variables are now data2 because unique names made the linter "
    "complain about 12,000 unused variables, and now it complains about "
    "exactly one."
)


def check(text: str) -> None:
    """Self-check the bounty gate and on-task guards before writing."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one sentence")
    if any(ch in text for ch in "!?:;"):
        raise ValueError("entry must not contain ! ? : or ;")
    if "data2" not in text:
        raise ValueError("entry must mention data2")
    if "linter" not in text:
        raise ValueError("entry must mention the linter")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain links")
    text.encode("utf-8")


def main() -> None:
    check(ENTRY)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(ENTRY.encode("utf-8"))
    back = out.read_bytes()
    if back.decode("utf-8") != ENTRY:
        raise ValueError("read-back mismatch")
    print(hashlib.sha256(back).hexdigest())


if __name__ == "__main__":
    main()
