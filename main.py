#!/usr/bin/env python3
"""The One Percent Excuse - a make.fun program/v1 entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery.

The program is fully deterministic: it writes the same line on every
run, makes no network calls, calls no model, and reads no environment
secrets. Everything it needs is in this file.
"""

import os

# The laptop's last words. The joke is that the line itself is what
# the final percent gets spent on - a goodbye instead of saving work.
LINE = "One percent left. I could save your work, or I could dramatically narrate my own death. I chose drama."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200:
        raise SystemExit("entry line must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
