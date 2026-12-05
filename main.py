#!/usr/bin/env python3
"""The Comment You Never Sent — make.fun entry.

Writes the one-sentence code review comment every engineer has wanted
to leave on a terrible pull request and never dared to send.
Stdlib only. The entry text lives in entry.txt next to this file;
this program copies it verbatim to the output path.
"""

import os
import sys

ENTRY = (
    "You renamed the variable to `data2`, deleted the tests that caught "
    "the bug, called it a refactor, and now I have to approve it with a "
    "straight face."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
