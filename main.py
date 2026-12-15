"""Write a one-line excuse for missing a 9 AM call.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 120 characters. This entry stays comfortably inside that limit,
avoids the worn alarm-clock / traffic / oversleeping excuses, and
keeps the whole joke inside a single sendable line.
"""

import os

# Revised after testing: the first draft sat exactly on the 120-char
# gate with no margin. This version is shorter, more specific, and
# lands its punchline on the final word.
EXCUSE = (
    "Sorry I missed the 9 AM call: spilled coffee, changed shirts, "
    "and proudly put on the other coffee-stained one."
)


def main() -> None:
    """Write the excuse to the grader's output path."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
