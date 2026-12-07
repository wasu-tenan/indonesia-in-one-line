"""Indonesia in One Line — entry program.

Writes a single line (at most 280 characters) promoting Indonesia to
the world to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only, no network, no clock, no randomness:
the output is fully deterministic.
"""

import os

ENTRY = (
    "Stand at Borobudur as mist lifts off the jungle and a "
    "thousand-year-old temple turns gold \u2014 then eat the best "
    "meal of your life for three dollars."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
