"""Dead Letter Office — pitch a game in one line.

Writes the one-line pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

PITCH = (
    "Dead Letter Office: deliver the dead's undelivered mail \u2014 open "
    "a letter, live its sender's final day, and hand it over yourself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
