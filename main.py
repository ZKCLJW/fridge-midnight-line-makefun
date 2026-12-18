"""Emit the midnight-fridge one-liner for the make.fun judges."""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight for 'just water' and emerged "
    "holding shredded cheese like a raccoon who had found the family "
    "jewels and intended to eat the evidence."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
