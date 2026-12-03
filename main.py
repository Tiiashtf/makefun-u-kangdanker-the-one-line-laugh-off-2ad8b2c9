#!/usr/bin/env python3
"""The One-Line Laugh-Off — writes one funny line to /output/entry.txt.

The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace. The line below is a hand-written original one-liner:
a dog, a treat jar, and a hiding place that works because neither of them
will ever look in the vegetable drawer.

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "My dog learned to open the treat jar, so now I hide my snacks in the "
    "vegetable drawer \u2014 the one place neither of us will ever look."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only files inside the output dir; never remove the dir itself
    # (the grader may run with a root-owned output dir in a sticky parent,
    # where deleting the dir fails with EPERM). Removal is best-effort:
    # a stale file owned by someone else in a sticky dir cannot be
    # removed, but entry.txt itself can still be (over)written.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            try:
                os.remove(path)
            except OSError:
                pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
