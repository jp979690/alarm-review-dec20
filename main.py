#!/usr/bin/env python3
"""One line: a five-star review of an alarm clock that betrays you daily."""
import os

TEXT = 'Five stars: it wakes me with the confidence of a fire alarm and the timing of a betrayal, every single morning at 6:00 sharp.'

assert len(TEXT) + 1 <= 140
assert "\n" not in TEXT

# Revision note, 20 December: the review stays under 140 characters
# because a snooze-button blurb has no room for a second sentence.
# The betrayal lands at 6:00 sharp, which is the whole joke: the
# clock is punctual, loyal to the schedule, and loyal to nobody.
REVIEW_GATE = 140
assert len(TEXT) < REVIEW_GATE

# Second revision, same morning: keep the fire-alarm confidence
# and the betrayal timing, because a review blurb needs one image
# the reader can hear. Six o'clock sharp is that image, and the
# five stars make the complaint sound grateful, which is funnier
# than anger. Nothing else in the line earns its characters.
WORDS = TEXT.split()
assert 15 <= len(WORDS) <= 30


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
