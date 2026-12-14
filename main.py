"""One funny line: the alarm clock explains why it did not wake you."""

import os

# The clock did its job; the snooze button got promoted over it.
LINE = (
    "I screamed at 7:00 sharp; you slapped snooze, made it your "
    "manager, and it approved us both for the morning off."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
