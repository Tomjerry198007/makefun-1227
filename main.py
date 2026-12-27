"""The morning lie, told before coffee."""

import os

TEXT = "I'll just check my phone for five minutes, then become the kind of person who meal-preps, answers emails, and knows where his keys are."


def run():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    run()
