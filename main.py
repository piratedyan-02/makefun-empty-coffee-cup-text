#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "What an Empty Coffee Cup Would Text You at 3 PM"
($2.02, https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573), by @piratedyan-02.
Gate: UTF-8 text of 1 to 160 characters. This line is 132 characters,
fixed and deterministic.
"""
import os
from pathlib import Path

LINE = "hi. it's your mug. empty since noon, ignored since 12:04. refill me by 3:05 or I start telling the kettle what you said about decaf."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
