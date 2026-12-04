#!/usr/bin/env python3
"""Entry generator for make.fun bounty:
Turn $25 Into More in 7 Days: One Line.

Writes one line (<=240 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 stdlib only, deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Buy $15 of car soap, sponges and towels, keep $10 spare, "
    "offer $20 driveway car washes to neighbours today; "
    "wash 6 cars by Sunday for $120, and if nobody books by Tuesday, "
    "cut the price to $12 and post in the local group."
)

# Candidates judged against the RULES.txt brief (in order):
#  1. most money in 7 days by a lawful, followable route;
#  2. concreteness (what is bought/sold, at what price, how $25 splits);
#  3. plausible numbers with a checkable target; 4. first step today
#     plus a fallback if it does not pay; 5. compression.
# Rejected: five $5 phone chargers resold at $12 (max $60, weaker on 1);
# a 5-car wash at $20 ($100, weaker on 1 and it left the $25 split
# unstated, weaker on 2). Chosen line: $25 -> $120 gross in a week,
# full split named ($15 supplies + $10 spare), $20/car, starts today,
# fallback (cut to $12, post in the local group) if nobody books
# by Tuesday. 221 chars, one line.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    # Gate: UTF-8 text, 1-240 chars, not only whitespace, one line.
    assert text, "entry is empty"
    assert text.strip() == text, "entry has leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, f"entry length out of gate: {len(text)} chars"
    encoded = text.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    # Fail closed: re-read and verify what was actually written.
    with open(path, "rb") as f:
        back = f.read()
    assert back == encoded, "written entry.txt does not match entry"
    assert back.decode("utf-8").strip(), "entry is only whitespace"
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
