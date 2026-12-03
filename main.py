#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer entry.

Writes the chosen one-line answer (Indonesian) to /output/entry.txt.
Deterministic: the same bytes on every run, no input, no network.
"""

import os

LINE = (
    "Tidak \u2014 air pun bisa berbohong: D\u2082O mengaku H\u2082O di KTP, "
    "padahal hidrogennya dua kali lebih berat dan diminum terus bisa membunuhmu."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read the bytes back and verify they are exactly the intended line:
    # one line, 1-140 characters, not only whitespace.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the intended line")
    text = written.decode("utf-8")
    if not (1 <= len(text) <= 140) or not text.strip():
        raise ValueError("entry.txt fails the 1-140 character gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")


if __name__ == "__main__":
    main()
