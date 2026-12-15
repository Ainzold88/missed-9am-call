#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one original one-line excuse to entry.txt in the output
directory chosen by MAKEFUN_OUTPUT_DIR, falling back to /output.
The line is a tight, deadpan mini-story: a self-inflicted setup,
a specific hiding place, and the punchline saved for the end.
It deliberately avoids the usual alarm-clock and traffic excuses.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I taught my toddler to hide my phone; she chose the "
    "rice cooker, so your 9 AM call seasoned the rice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
