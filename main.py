#!/usr/bin/env python3
"""Write the one-line entry for this make.fun bounty."""

import os
from pathlib import Path

ENTRY = "Eleven months in your hall stand, opened twice and inside-out both times — so when the café waitress dried me by her radiator and called me hers, I stayed."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
