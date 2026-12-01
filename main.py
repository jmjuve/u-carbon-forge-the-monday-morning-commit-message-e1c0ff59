#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one commit-message-style sentence explaining why production
broke on Monday morning to out/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

ENTRY = "fix: revert Friday's 4:59pm 'tiny, safe' change that waited all weekend to break prod on Monday morning."

MAX_CHARS = 140


def main():
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be exactly one line, got an embedded newline")
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(
            f"Entry must be 1-{MAX_CHARS} non-whitespace characters, "
            f"got {len(ENTRY)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read-back check: the written file must round-trip exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("Read-back check failed: entry.txt does not match ENTRY")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
