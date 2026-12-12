#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late -- make.fun entry.

Writes one single line (<=200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt and self-checks the gate:
exactly one line, 1-200 characters, not only whitespace.
"""
import os
import sys

ENTRY = "I was on time until my bed filed a restraining order against mornings and subpoenaed me as a witness."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Self-check the gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    assert len(lines) == 1, f"gate failed: {len(lines)} lines"
    assert 1 <= len(lines[0]) <= 200, f"gate failed: {len(lines[0])} chars"
    assert lines[0].strip(), "gate failed: blank entry"
    assert lines[0] == ENTRY, "gate failed: entry.txt differs from ENTRY"
    os.chmod(path, 0o644)
    print(f"OK: entry.txt = {len(lines[0])} chars, 1 line, {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
