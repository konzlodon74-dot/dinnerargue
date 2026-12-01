#!/usr/bin/env python3
"""Writes one unpopular food opinion to /output/entry.txt."""

import os

LINE = "Soggy cereal is superior — the crunch is just an obstacle course between you and actual flavor."


def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert 1 <= len(LINE) <= 180, f"length {len(LINE)} out of range"
    assert LINE.strip(), "must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
