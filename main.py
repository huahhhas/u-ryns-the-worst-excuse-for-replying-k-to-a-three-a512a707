#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — entry program.

Writes one original, funny one-line excuse to /output/entry.txt.
"""
import os

ENTRY = ("Sorry — I read all three paragraphs, wrote a heartfelt reply, "
         "and autocorrect compressed my entire emotional range into a single 'k'.")

# Gate the line the same way the house scorer does: one line of plain
# UTF-8 text, 1-280 characters, not only white space.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only white space"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
