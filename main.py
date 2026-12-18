#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Bug: face unlock fails every time I wear sunglasses, a wig "
    "and a fake moustache to test face unlock"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
