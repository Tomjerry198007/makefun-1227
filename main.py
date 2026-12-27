"""Hire me, hallucinations only pre-coffee."""

import os

PITCH = 'Hire me: I debug prompts, meet deadlines, and only hallucinate before coffee, never in production.'


def deliver():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PITCH + "\n")


if __name__ == "__main__":
    deliver()
