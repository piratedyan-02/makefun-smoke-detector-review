#!/usr/bin/env python3
"""Write a smoke detector's one-line restaurant review to /output/entry.txt.

Entry for the make.fun bounty "Smoke Detector Restaurant Review"
($2.01, https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line of at most 180
characters, a scathing review of dinner from the kitchen smoke detector
that watched it happen, built on a recognisable kitchen image (burnt
toast and a tea towel waved at the alarm) with the laugh landing fast.
"""

import os
from pathlib import Path

LINE = (
    "One star: he set the toast ablaze, waved a tea towel at me like I "
    "was the problem, then served it as 'artisan charcoal.' I screamed "
    "because someone had to."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
