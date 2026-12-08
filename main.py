#!/usr/bin/env python3
"""One-Line Memecoin Pitch -- QUIXOTHL.

Writes a single-sentence pitch for a made-up memecoin to /output/entry.txt.
Gate (make.fun program/v1): UTF-8 text, 1-160 characters, not only
whitespace, exactly one sentence.
"""

import os
import re

ENTRY = "Buy QUIXOTHL \u2014 the first memecoin named after a typo we've decided to defend to the death."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def check_gate(text: str) -> None:
    """Fail loudly unless the entry passes the competition gate."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if len(sentences) != 1:
        raise SystemExit(
            f"gate failed: entry has {len(sentences)} sentences, need exactly 1"
        )


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back what landed on disk and re-check it: the file the judge
    # reads must be exactly the gated entry, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("gate failed: /output/entry.txt does not match the entry")
    check_gate(written)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH} (read-back verified)")


if __name__ == "__main__":
    main()
