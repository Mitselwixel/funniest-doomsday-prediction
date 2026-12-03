#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt. One
line, no trailing newline, so the file holds exactly the prediction
text.

Gate: UTF-8 text of 1-200 characters, not only white space. The line
names a specific end-of-the-world day (February 29th, 2028) and a
short funny reason (the leap day collecting its lent hours, with
interest) — the day itself is the mechanism of the joke.
"""

import os

LINE = "The world ends on February 29th, 2028, when the leap day comes to collect the 24 hours it lent us \u2014 with interest."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
