#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single patch-note line for Planet Earth v2.0 to entry.txt.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    # One change (forecasts fixed) + one specific surprise (only for
    # yesterday), in a straight-faced changelog voice. No setup beyond it.
    "Fixed: weather forecasts are now 100% accurate \u2014 for yesterday. "
    "Today's forecast remains a known issue."
)


def main() -> None:
    entry = ENTRY
    # Gate: 1-180 characters, a single line, not only whitespace.
    assert 1 <= len(entry) <= 180, f"entry length {len(entry)} out of range"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = os.path.join(out_dir, "entry.txt")
    else:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # Exactly one line: no trailing newline.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
