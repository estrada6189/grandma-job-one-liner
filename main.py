#!/usr/bin/env python3
"""Explain a modern job to Grandma in one line — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Grandma, I watch 12 strangers wrestle one pickle jar "
    "and write down the exact twist where each one starts swearing."
)


def main() -> None:
    assert LINE.strip(), "LINE must be non-blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be single-line"
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 characters"
    assert len(LINE.split()) <= 25, "LINE must be at most 25 words"
    assert LINE.endswith("."), "LINE must end with a period"
    assert LINE.count(".") == 1, "LINE must contain exactly one period"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
