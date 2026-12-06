#!/usr/bin/env python3
"""Round 3 entry: One Line, No Mercy: Roast Your Wi-Fi.

Writes one deterministic roast line to /output/entry.txt.
"""
import os

LINE = (
    "On 14 February 2027 my Wi-Fi died at 23:59, one minute before my "
    "anniversary call ended, then returned at midnight with five bars "
    "and zero remorse."
)


def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
