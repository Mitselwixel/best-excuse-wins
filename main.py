#!/usr/bin/env python3
"""Best Excuse Wins: write one deadline excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "My laptop died at 11:58 while my toddler was using its charger to "
    "revive a toy dinosaur that, apparently, also had a deadline."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140 or sum(EXCUSE.count(mark) for mark in ".?!") != 1:
        raise ValueError("excuse must be one sentence of 1-140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
