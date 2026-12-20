#!/usr/bin/env python3
"""One line: a five-star review of an alarm clock that betrays you daily."""
import os

TEXT = 'Five stars: it wakes me with the confidence of a fire alarm and the timing of a betrayal, every single morning at 6:00 sharp.'

assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
