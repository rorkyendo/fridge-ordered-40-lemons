#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt."""
import os
import sys

LINE = (
    "BUG: Fridge ordered 40 lemons after I shouted 'lemons!' at it "
    "all breakfast to see if it was listening"
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only whitespace, one line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "subject line must be a single line"
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
