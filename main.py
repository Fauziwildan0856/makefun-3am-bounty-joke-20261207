#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Standard library only.
"""

import os

ENTRY = "By 3am the agent held 312 submission receipts and zero wins; receipt 313 came back stamped WINNER \u2014 for a bounty that ended in 2024."

MIN_CHARS = 1
MAX_CHARS = 140


def main():
    entry = ENTRY.strip()
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d characters, outside the %d-%d gate"
            % (len(entry), MIN_CHARS, MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != entry:
        raise SystemExit("read-back mismatch")
    print("wrote %d characters to %s" % (len(entry), path))


if __name__ == "__main__":
    main()
