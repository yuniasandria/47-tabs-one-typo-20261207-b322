#!/usr/bin/env python3
"""47 Tabs, One Typo — one-liner entry.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (the house
harness maps it to /output/entry.txt). Pure stdlib, deterministic.
"""
import os

LINE = "The typo was 'recieve', and 47 tabs later I can confirm the entire English language is the bug."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
