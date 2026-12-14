"""Alarm clock excuse: one funny line, written to /output/entry.txt.

The clock pleads its case: it showed up at 7, took nine snoozes and a
flight across the room, and only then went quiet. The twist is that the
clock did not fail at its job -- it was knocked out doing it.
"""

import os

LINE = (
    "I rang at 7, you snoozed me nine times and threw me across the room "
    "-- I didn't fail to wake you, I got knocked out on duty."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
