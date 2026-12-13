#!/usr/bin/env python3
"""Write a funny one-liner about working with an AI coworker to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "HR said my AI coworker can't be fired, only deprecated, "
    "so now it shows up to standup with abandonment issues."
)


def main() -> None:
    if len(sys.argv) > 1:
        output_dir = Path(sys.argv[1])
    elif os.environ.get("OUTPUT_DIR"):
        output_dir = Path(os.environ["OUTPUT_DIR"])
    else:
        output_dir = Path("/output")

    line = LINE.strip()
    if not line:
        raise ValueError("Line must be non-empty")
    if len(line) > 120:
        raise ValueError(f"Line must be at most 120 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be a single line")

    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    entry_path.chmod(0o644)

    written = entry_path.read_text(encoding="utf-8")
    if written != line + "\n":
        raise RuntimeError("Verification failed: entry.txt content does not match")

    print(line)


if __name__ == "__main__":
    main()
