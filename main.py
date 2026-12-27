"""A houseplant explains its dramatic exit."""

import os

LINE = "I didn't die from neglect; I faked it after the third week of being watered with leftover coffee and motivational speeches."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
