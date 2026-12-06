#!/usr/bin/env python3
"""Writes one one-line excuse to /output/entry.txt."""
import os

TEXT = "I ran the migration exactly as written — it moved the users table to /dev/null, where every query now returns instantly and downtime is zero."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
