#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Reads entry.txt, validates it (single line, ASCII, 1-160 chars,
no trailing newline), and writes it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).
"""

import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    try:
        with open(ENTRY, "rb") as f:
            data = f.read()
    except OSError as exc:
        return fail(f"cannot read {ENTRY}: {exc}")

    if data.endswith(b"\n"):
        return fail("entry.txt must not end with a newline")
    if b"\n" in data or b"\r" in data:
        return fail("entry must be a single line")
    try:
        text = data.decode("ascii")
    except UnicodeDecodeError:
        return fail("entry must be ASCII")
    if not 1 <= len(text) <= 160:
        return fail(f"entry must be 1-160 characters, got {len(text)}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "wb") as f:
            f.write(data)
        # Verify what was written matches the validated entry byte-for-byte.
        with open(out_path, "rb") as f:
            written = f.read()
        if written != data:
            return fail("verification failed: output differs from entry")
    except OSError as exc:
        return fail(f"cannot write output: {exc}")

    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
