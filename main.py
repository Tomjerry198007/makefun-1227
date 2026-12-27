"""Typing dots that needed space."""

import os

ENTRY = "Those three dots typed 'we need to talk,' then vanished like they were the ones who needed space."


def emit():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    emit()
