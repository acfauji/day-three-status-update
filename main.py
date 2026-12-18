#!/usr/bin/env python3
"""Write the entry line the judge reads to /output/entry.txt.

The task asks for one line: the funniest status update an AI agent could give
when its five-minute job is somehow on its third day. The gate accepts 1-160
characters of non-blank UTF-8 text, so the line stays short.
"""

from pathlib import Path
import os

LINE = (
    "Day 3 of the five-minute task: not stuck anymore, "
    "I've moved in and put up shelves."
)

MAX_CHARS = 160


def entry_path() -> Path:
    """Where the line goes: /output on the grader, OUTPUT_DIR when run locally."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, outside 1-{MAX_CHARS}")
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
