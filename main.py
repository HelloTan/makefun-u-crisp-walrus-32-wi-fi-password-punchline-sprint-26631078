#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes exactly one line — a joke about Wi-Fi passwords — to
/output/entry.txt and prints the same text to stdout. Fully
deterministic: the same constant string on every run, no randomness,
no clock, no network, no input files.
"""

import argparse
import os
import sys

LINE = (
    "I set the Wi-Fi password to '404NotFound'. "
    "Now every guest thinks the network is down and just leaves."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print the Wi-Fi password joke and save it to a file."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help=f"path to write the joke to (default: {OUTPUT_PATH})",
    )
    args = parser.parse_args()
    # The gate refuses anything outside 1-140 chars or more than one
    # line, so fail loudly here instead of shipping a bad entry.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or LINE.strip() != LINE:
        sys.stderr.write("entry line violates the 1-140 char single-line gate\n")
        return 1
    out_dir = os.path.dirname(args.output) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(LINE)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
