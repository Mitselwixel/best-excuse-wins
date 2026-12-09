#!/usr/bin/env python3
"""Best Excuse Wins: write one deadline excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "I finished it at 11:57, then my toddler unplugged the router to "
    "charge his toy dinosaur, which apparently also needed the internet."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
