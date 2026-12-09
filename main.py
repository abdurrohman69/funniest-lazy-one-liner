"""The Funniest Lazy One-Liner — one line about being lazy, at most 200 characters.

Writes the entry line to /output/entry.txt for the judge.
"""

import os

LINE = (
    "I paid $18 for a grocery app to avoid the store, then ate dry cereal "
    "for dinner because the bag was sitting outside my door."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
