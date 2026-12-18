"""Your Pillow Texts You at Midnight.

Writes one short funny line: the 12 a.m. text from the pillow.
"""

from pathlib import Path

LINE = "u up? i'm memory foam, i remember every dent your head has made, so stop telling people you sleep alone."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
