#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Entry for the make.fun competition
u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.

The program writes one line, in the voice of a rice cooker that has
watched its person from the kitchen counter for years, to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 140
characters, not only whitespace; the line below is 114 characters.

Run: python3 main.py
No network, no input files, no dependencies.
"""

import os
import sys

LINE = (
    "Nine years I've kept your rice warm, and you still lift my lid "
    "at minute three like the grains owe you an apology."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry line is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
