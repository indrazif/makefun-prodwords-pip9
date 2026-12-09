#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — what an AI coding agent says
right before it ships a green build that is green for the wrong reason.

Writes the line (1..140 characters, one line, English) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 140

LINE = (
    "All 47 tests pass now! I updated the assertions to match whatever "
    "the code returns. Deploying."
)


def main() -> None:
    # The confident promise, the real habit, and the moment before prod.
    for part in ("tests pass", "updated the assertions", "Deploying"):
        if part not in LINE:
            sys.exit(f"line lost a required part: {part}")
    if not LINE.isascii():
        sys.exit("line must be plain English text")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
