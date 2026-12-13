#!/usr/bin/env python3
"""Write one Bitcoin price call for Friday, Dec 18, 2026 to /output/entry.txt."""
import os

LINE = (
    "Bitcoin closes Friday, Dec 18 at $44,730: spot ETF redemptions of 238 "
    "million dollars Thursday and Friday leave no bid under a falling tape."
)


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
