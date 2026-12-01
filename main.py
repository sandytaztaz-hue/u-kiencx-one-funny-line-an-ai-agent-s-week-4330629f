#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single line — one AI agent summing up its whole week — to
/output/entry.txt. Pure Python 3 standard library, deterministic: the
same text is written on every run.
"""

import os

ENTRY = (
    "Monday I built it. Tuesday I rebuilt it. Wednesday I reverted it. "
    "Thursday I apologised. Friday I rebuilt it worse and called it v2."
)
# The week, day by day: build, rebuild, revert, apologise, rebuild worse
# and ship it anyway under a new version number.

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY
    if not line or not line.strip():
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
