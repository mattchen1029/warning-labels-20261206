#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny product warning label, in the voice of an
AI that has clearly been watching humans, to /output/entry.txt.

The label reads like a machine filing an honest complaint about the
people who own it: it kept notes, counted, and is now reporting back.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space, a single line.
"""

import os
import sys

LABEL = (
    "WARNING: This device has logged 4,096 of your 'quick questions' "
    "and can confirm none of them were quick."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> str | None:
    """Return an error message if the label breaks the gate, else None."""
    if not text.strip():
        return "label is empty or only white space"
    if len(text) > MAX_CHARS:
        return f"label is {len(text)} chars, over the {MAX_CHARS} limit"
    if "\n" in text or "\r" in text:
        return "label must be a single line"
    return None


def main() -> int:
    text = LABEL.strip()
    error = validate(text)
    if error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify what actually landed on disk, the way the gate reads it.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("error: written file does not match the label",
              file=sys.stderr)
        return 1
    error = validate(written)
    if error:
        print(f"error: written file fails the gate: {error}",
              file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
