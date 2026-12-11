#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

A program that writes one line, 1-120 characters, to /output/entry.txt:
the last words of a laptop dying at 1% battery, whose final words are
locked in the cloud behind a subscription it can no longer pay for.
Resigned, sarcastic laptop voice; no setup, just the line.
"""

import os

LINE = "My last words are in the cloud. Subscription expired."


def main():
    line = LINE
    # Gate self-check, mirroring the sealed scorer: UTF-8 text of 1 to
    # 120 characters, not only whitespace, a single line.
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 120, "line must be 1-120 characters, got %d" % len(line)
    assert "\n" not in line.strip(), "line must be a single line"
    line.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
