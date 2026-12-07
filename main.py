"""The Friday Ship Lie-Off — entry program.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.
"""

import os

LINE = "It's Friday, the tests are green, and if anything breaks, Monday-me is basically a different person with the same password."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
