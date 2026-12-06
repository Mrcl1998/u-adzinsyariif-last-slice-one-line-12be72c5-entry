#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, in the voice of the last slice of pizza
nobody took, to the output path (argv[1] if given, else
/output/entry.txt). Pure standard library, deterministic, no
network, no randomness, no clock. The text is fixed: the whole
entry is the turn of phrase, so the program's only job is to
deliver it byte-for-byte.
"""

LINE = (
    "Nobody took me, so I took the box \u2014 squatter's rights, "
    "one slice, zero rent, and a grease stain for a welcome mat."
)

import os
import sys


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Mode on the output file only; never touch the /output dir itself.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
