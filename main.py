#!/usr/bin/env python3
"""Write the one-line 2030 prediction entry to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR if set, otherwise /output.
The text is a single line of 180 characters or fewer, written
deterministically with no trailing newline.
"""
import os

ENTRY = (
    "In 2030, your AI will date their AI first; you'll only meet in "
    "person if both survive the small talk."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
