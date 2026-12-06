"""The Friday Ship Lie-Off -- make.fun entry.

Writes one line (<=140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

LINE = "The feature flag is off, so technically I shipped nothing \u2014 and nothing has never once broken prod on a Friday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
