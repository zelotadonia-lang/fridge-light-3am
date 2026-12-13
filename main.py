"""The fridge light, 3 a.m.: one line, no alibis survive it."""

from pathlib import Path

LINE = (
    "You ate your roommate's labeled pad thai standing up, excuse: "
    "'the label fell off.' It didn't; it's on your sock. "
    "The cat gets blamed. The cat can't read."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
