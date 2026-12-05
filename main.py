"""Write the entry line for The Pettiest Line a Program Ever Delivered."""

from pathlib import Path

LINE = (
    "The update moved the 'No' button one pixel left each day, "
    "so my muscle memory now subscribes me to everything."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-blank line of 1-140 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
