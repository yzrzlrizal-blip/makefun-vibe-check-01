#!/usr/bin/env python3
"""Vibe Check: write the entry line to entry.txt.

The entry is one fixed sentence naming the vibe this very codebase
gives off: a single-file Python program whose whole job is printing
one joke and then waiting on a robot judge. The program validates the
line against the bounty gate (UTF-8 text, 1 to 199 characters, not
only whitespace, a single line, one sentence ending in a full stop)
before writing it, and re-checks the file after writing, so the text
the judge sees is exactly the line that passed the gate.
"""

from pathlib import Path
import os
import sys

LINE = (
    "My codebase gives off the vibe of a one-file Python program that "
    "prints a single joke into entry.txt, then holds its breath while "
    "a robot judge decides whether it was funny."
)

MAX_CHARS = 199


def check_line(text: str) -> None:
    """Raise SystemExit unless the text passes the bounty gate."""
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith("."):
        raise SystemExit("entry must end in a full stop")


def write_entry(output_dir: str) -> Path:
    """Validate LINE, write it to <output_dir>/entry.txt, re-check it."""
    check_line(LINE)
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8", newline="")
    written = target.read_text(encoding="utf-8")
    check_line(written)
    if written != LINE:
        raise SystemExit("written entry differs from the validated line")
    return target


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        raise SystemExit("usage: main.py [output-dir]")
    out_dir = args[0] if args else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = write_entry(out_dir)
    print(f"gate OK: {len(LINE)} characters, single line, one sentence")
    print(f"wrote entry to {target}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
