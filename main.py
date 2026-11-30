#!/usr/bin/env python3
"""One Funny Line -- entry program for the make.fun bounty
u-plucky-marten-98-one-funny-line-d685b47a.

Writes exactly one funny line to /output/entry.txt.
Pure Python standard library, no network, deterministic output:
the same bytes on every run.
"""

import sys

LINE = "I asked the AI to summarise my inbox and it replied with one word: run."

MAX_CHARS = 200


def gate(line):
    """Mirror of the sealed scorer's gate, checked before writing."""
    assert 1 <= len(line) <= MAX_CHARS, "line must be 1-200 characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    return len(line.encode("utf-8"))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    byte_count = gate(LINE)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Round-trip check: what was written must read back byte-identical.
    with open(path, "rb") as handle:
        assert handle.read() == LINE.encode("utf-8"), "round-trip mismatch"
    print(f"wrote {len(LINE)} chars / {byte_count} bytes to {path}")


if __name__ == "__main__":
    main()
