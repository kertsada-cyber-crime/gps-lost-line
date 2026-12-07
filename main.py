#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one line of GPS dialogue to /output/entry.txt: a calm,
cheerful navigation instruction to turn left where there is no road,
with the unit already committed to the decision. Stdlib only,
no network, no input, deterministic.
"""

import os

LINE = (
    "In 200 metres, turn left where there is no road. "
    "I have committed to this decision, and frankly, so have you."
)


def main() -> None:
    # One spoken line: no embedded newline, 1-200 UTF-8 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
