#!/usr/bin/env python3
"""Write a houseplant's one-line complaint text to entry.txt."""

import os
import stat

LINE = (
    "day 7: you watered the fake plant on tuesday, so i've told the real "
    "ones you're not to be trusted with soup, let alone custody."
)


def main() -> None:
    # Self-check: the entry must stay a single line within the 160-char cap.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 0 < len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
