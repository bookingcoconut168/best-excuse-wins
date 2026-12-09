#!/usr/bin/env python3
"""Best Excuse Wins.

A program that writes one sentence: the funniest excuse for missing a
deadline. The excuse is a concrete, sayable human moment -- a cat stepping
on the keyboard and sending the finished report to the wrong person -- and
the laugh comes from the sharp turn: instead of submitting the report, the
deadline was spent apologising to the ex who received it.
"""

import os
from pathlib import Path

LINE = "My cat stepped on my keyboard and sent the finished report to my ex, so I spent the deadline apologising instead of submitting it."

def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
