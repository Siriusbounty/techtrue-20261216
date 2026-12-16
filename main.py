#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — Sirius entry.

Writes one technically-true late excuse (<=180 chars) to
/output/entry.txt when /output exists, else ./entry.txt.
Deterministic, stdlib only.

The excuse is literally true by construction: the address was gated
behind accepting the terms, and the reading really happened — all of it.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 the app wouldn't show the address until "
    "I accepted the terms, so I actually read them. All 14,000 words."
)


def main() -> None:
    assert len(EXCUSE) <= 180, len(EXCUSE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
