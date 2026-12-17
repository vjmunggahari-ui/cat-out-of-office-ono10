#!/usr/bin/env python3
"""Write the cat's one-line out-of-office auto-reply to entry.txt."""

import os

ENTRY = (
    "Thank you for your email. My human is on vacation for six days "
    "and will be ignored for six days upon return, in accordance "
    "with policy."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
