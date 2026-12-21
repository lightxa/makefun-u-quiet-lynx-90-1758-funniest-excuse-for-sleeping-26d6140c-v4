#!/usr/bin/env python3
"""Write one short excuse for sleeping through an alarm."""

import sys
from pathlib import Path

LINE = (
    "I dreamed I heard the alarm, showered, got dressed, and left on time, "
    "so I have already done this morning once."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
