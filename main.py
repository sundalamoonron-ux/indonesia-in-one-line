#!/usr/bin/env python3
"""Indonesia in One Line — entry writer.

Writes one vivid line promoting Indonesia to /output/entry.txt.
The line paints a single concrete scene a reader can stand in:
sunrise over Mount Batur's smoking crater, kopi tubruk in hand —
then closes with the book-now pull (cheap, one flight away).
"""
import os

ENTRY = "Watch the sun rise over Mount Batur's smoking crater, kopi tubruk warming your hands — Indonesia is the cheapest 'how is this real' you'll ever buy, and it's only one flight away."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: read back and enforce the competition gate
    # (UTF-8 text, 1 to 280 characters, not only whitespace).
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, must be 1-280"
    assert text.strip(), "gate: entry is blank"

if __name__ == "__main__":
    main()
