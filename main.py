#!/usr/bin/env python3
"""The strangest gift tag under the tree, in one line.

A ring thrown into a lake in 1974 comes back under the Christmas
tree, and the fish who kept it for fifty-two years sends his
regards: the gift is small, the story behind it is not.
"""
import os

LINE = (
    "To: Grandma. From: Grandpa. It's the ring you threw in the "
    "lake in 1974. The fish sends his regards."
)


def check(line):
    # The gate allows 1..120 characters; the tag must read as a tag
    # (To/From), name the exact year, and land the fish punch last.
    assert 1 <= len(line) <= 120, len(line)
    assert line.startswith("To: Grandma. From: Grandpa.")
    assert "1974" in line
    assert line.endswith("The fish sends his regards.")
    assert "\n" not in line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
