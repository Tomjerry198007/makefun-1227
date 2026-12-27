"""My dreams file for unemployment at dawn."""

import os

WORDS = "You don't wake me up, you just announce the exact moment my dreams file for unemployment."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(WORDS + "\n")


if __name__ == "__main__":
    write_entry()
