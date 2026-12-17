#!/usr/bin/env python3
"""Make Fun entry builder — u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.

Builds the one-line confession entry for the "worst advice you ever actually
followed" bounty and writes it to entry.txt in $MAKEFUN_OUTPUT_DIR (fallback
/output). Stdlib only, fully deterministic: no randomness, no clock reads.

Entry contract (see RESEARCH.md):
  * exactly one line, gate 140 chars, target band 105-137
  * advice from a named person with a recurring habit, visibly followed
  * concrete, embarrassing cost; final clause escalates (still apologising)
"""

import os

SLUG = "u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460"

# The working line: a named person (Mom) with a recurring habit ("always
# says"), visibly followed (unplugged the fridge), embarrassing cost (the
# smell), escalating close (still apologising). 133 chars, inside 105-137.
ENTRY = (
    "Mom always says 'unplug everything when you travel,' so I unplugged "
    "the fridge; I'm still apologising to my neighbours for the smell."
)

GATE = 140
BAND_MIN, BAND_MAX = 105, 137


def build_output_dir() -> str:
    """Pick the destination: MAKEFUN_OUTPUT_DIR wins, /output is the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line: str) -> None:
    """Guard the persona contract before anything is written to disk."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > GATE:
        raise ValueError("entry exceeds the 140-char gate")
    if not (BAND_MIN <= len(line) <= BAND_MAX):
        raise ValueError("entry outside the 105-137 target band")


def main() -> None:
    validate(ENTRY)
    out_dir = build_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print("entry chars:", len(ENTRY))
    print("entry file:", out_path)


if __name__ == "__main__":
    main()
