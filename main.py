"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "You took 214 screenshots this month, sent none, and I'm dying "
    "at 3% holding evidence you'll never open."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "entry exceeds 25 words"
    assert len(LINE) <= 200, "entry exceeds 200 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
