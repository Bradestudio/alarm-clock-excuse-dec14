"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I hit my own snooze at 7 \u2014 yesterday you threw me "
    "into the wall, and I'm an alarm clock, not a boomerang."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
