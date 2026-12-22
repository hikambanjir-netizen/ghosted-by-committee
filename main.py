#!/usr/bin/env python3
"""Write the one-line excuse for forgetting to reply to a text."""

import os
from pathlib import Path

LINE = (
    "Sorry, I forwarded your text to a friend for reply advice, "
    "they left me on read, and now you've been ghosted by committee."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1..200 characters, one line, not only whitespace.
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() == line and "\n" not in line and "\r" not in line
    assert line.endswith(".") and line.count(".") == 1


def main() -> None:
    check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
