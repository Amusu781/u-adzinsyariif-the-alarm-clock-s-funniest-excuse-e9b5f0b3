#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's one-line excuse to /output/entry.txt.
Python 3 stdlib only, no network.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

# The excuse, spoken by the clock itself. Three beats: the owner hit
# snooze four times, the clock took it personally, and the punch lands
# in the final clause.
ENTRY = "You hit snooze four times, so I took it personally and slept in out of spite."


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never OUT itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: UTF-8 text, 1-100 characters, not only white space, single line.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, must be 1-100"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    # Write exactly the line, no trailing newline, so the file's
    # character count is the entry's character count.
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
