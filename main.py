#!/usr/bin/env python3
"""Pitch a Game in One Line — entry writer.

Writes a single original game pitch (one line, <=140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic, no network.
"""

import os

PITCH = (
    "Fortune Cookie: you write the fortunes, then watch whoever cracks "
    "yours fall in love, quit their job, or win the lottery."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
