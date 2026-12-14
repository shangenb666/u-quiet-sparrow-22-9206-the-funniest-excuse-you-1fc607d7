"""Funniest oversleeping excuse, 120 characters max.

Craft: five alarms set (the defence), the cat on the phone at 6:30
(the culprit), and exposure that has already happened -- the boss
already has the paw-print selfie as evidence.
"""

import os

# Character cap checked: 116 of 120 characters, 116 UTF-8 bytes.
ENTRY = (
    "I set five alarms; my cat sat on the phone at 6:30, snoozed "
    "every one, and my boss already got the paw-print selfie."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
