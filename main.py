#!/usr/bin/env python3
"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You jam in a frozen bagel, skip defrost, crank me to 6, then act "
    "shocked it's black — I just did exactly what 6 means."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
