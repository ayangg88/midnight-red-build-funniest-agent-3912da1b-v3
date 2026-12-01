#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — one-line entry.

The program writes a single excuse, the funniest line an AI coding agent
gives when the build is still red at midnight, to /output/entry.txt,
where the make.fun judge reads it.
"""

import os

ENTRY = "The build closed my bug report as 'works as intended' — apparently the intent was red."


def main():
    # The gate refuses entries outside 1–180 characters, so check first.
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1–180 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
