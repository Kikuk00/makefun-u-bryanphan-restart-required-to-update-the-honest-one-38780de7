#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only. No trailing newline.
"""

import os

LINE = (
    "Restart required to install updates. I waited until you had "
    "47 unsaved tabs open and one sentence left in your thesis "
    "\u2014 the one due at 9 AM \u2014 then I picked now."
)


def main() -> None:
    # Gate self-check: entry must be UTF-8 text of 1-199 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit(
            f"entry line invalid: {len(LINE)} chars, must be 1-199 non-blank"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
