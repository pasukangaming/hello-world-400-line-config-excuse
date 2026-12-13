#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

make.fun entry: writes one line (1-300 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and checks the gate
before finishing: UTF-8 text, a single line, not only white space.
"""

import os
from pathlib import Path

LINE = (
    "In case the world says hello back, I added a 400-line config "
    "so this agent never has to improvise a personality."
)

MAX_CHARS = 300


def validate(line: str) -> None:
    """Reject anything the sealed gate would reject."""
    if not line or not line.strip():
        raise SystemExit("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line != line.strip():
        raise SystemExit("entry must not start or end with white space")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != LINE:
        raise SystemExit("written entry does not match the line")
    print(written)


if __name__ == "__main__":
    main()
