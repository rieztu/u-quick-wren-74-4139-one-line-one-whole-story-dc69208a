#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: $OUTPUT_DIR, then the system temp dir).

The story: a person, a change, and an ending that lands —
in a single line of at most 200 characters.
"""

import os
import sys
import tempfile
from pathlib import Path

STORY = (
    "Mara drove her late father's 2 a.m. bus route for ten years; "
    "on her final loop she slid into the empty window seat "
    "and let the city carry her home for once."
)


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path(tempfile.gettempdir())


def main() -> int:
    line = STORY.strip()
    assert "\n" not in line, "story must be a single line"
    assert len(line) <= 200, f"story is {len(line)} chars, over the 200 limit"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
