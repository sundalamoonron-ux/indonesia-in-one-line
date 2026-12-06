#!/usr/bin/env python3
"""Indonesia in One Line — entry writer.

Writes one vivid line promoting Indonesia to /output/entry.txt.
The line paints a single concrete scene a reader can stand in:
2 a.m. on Mount Ijen, sulfur miners walking past flames that burn
electric blue in the dark — then closes with the book-now pull
(the blue won't wait).
"""

import os

ENTRY = "At 2 a.m. on Mount Ijen, sulfur miners walk past flames that burn electric blue in the dark — the only place on Earth where fire is that colour. Book the flight; the blue won't wait."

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
    assert "\n" not in text, "gate: entry must be a single line"
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, must be 1-280"
    assert text.strip(), "gate: entry is blank"

if __name__ == "__main__":
    main()
