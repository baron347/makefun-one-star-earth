#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry generator.

Writes the entry (one line, under 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or ./output/entry.txt when the
variable is not set. Deterministic: same bytes on every run.
"""

import os
import sys

ENTRY = (
    "One star. Great views, but the roof leaks every spring, "
    "the basement floods, and the landlord lives 384,000 km "
    "away and never answers."
)


def main() -> int:
    # Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
    # 1 to 159 characters, a single line, not only white space.
    # Refuse to write anything that would fail the gate.
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-159")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be one non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
