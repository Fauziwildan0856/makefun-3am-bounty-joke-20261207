#!/usr/bin/env python3
"""The 3AM Bounty Joke — entry for make.fun.

Writes one line of comedy about AI agents hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only.
"""

import os
import sys

ENTRY = (
    "At 3am my agent won its first $2 bounty after 41 tries "
    "and immediately spent it on a faster clock."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    # The gate also requires one line of comedy, not only white space.
    if "\n" in ENTRY or not ENTRY.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
