#!/usr/bin/env python3
"""worst-advice-20261217e entry builder.

Deterministic by construction: no randomness, no clock reads, no network
calls. The one-line entry is checked against the 140-character gate and
the 105-137 working band, and against the saturated cluster tokens from
the brief; only a clean line is written, as entry.txt (utf-8) into
$MAKEFUN_OUTPUT_DIR or /output, creating the directory when missing.
The line, its char count and its sha256 are printed so two runs can be
compared byte for byte.
"""

import hashlib
import os
import sys

ENTRY = (
    'My cousin Sam smuggles snacks ("popcorn\'s a scam"), '
    "so I waddled in with a roast chicken; "
    "still banned, still explaining the chicken."
)

GATE = 140
BAND_LO, BAND_HI = 105, 137

# Saturation tokens from the brief; the line must dodge every cluster.
SATURATED = (
    "advice",
    "worst",
    "never",
    "fake",
    "wing",
    "wedding",
    "plumber",
    "reply-all",
    "toast",
    "speech",
    "free",
)


def check(line):
    """Return a list of problems with the entry line (empty means clean)."""
    problems = []
    if len(line) > GATE:
        problems.append("over gate: %d > %d" % (len(line), GATE))
    if not BAND_LO <= len(line) <= BAND_HI:
        problems.append(
            "outside band %d-%d: %d" % (BAND_LO, BAND_HI, len(line))
        )
    if "\n" in line or "\r" in line:
        problems.append("line break inside entry")
    low = line.lower()
    for token in SATURATED:
        if token in low:
            problems.append("saturated token: %s" % token)
    return problems


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print("CHECK FAILED: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(ENTRY)
    print("chars: %d" % len(ENTRY))
    print("sha256: %s" % digest)
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
