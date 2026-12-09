#!/usr/bin/env python3
"""Write one out-of-office line to /output/entry.txt.

The line has to work as a real auto-reply first: it says when its author
is back and how to reach them if something is truly urgent. On top of
that skeleton it needs one concrete, human detail, because a generic
"away until Monday" is exactly what an inbox full of auto-replies
already sounds like. A small set of candidate lines is scored on those
qualities and the best one is written out, deterministically.
"""

import os

# Every candidate is a single line a person could actually set as their
# auto-reply: a return day, an urgent escape hatch, and one specific
# detail that belongs to somebody in particular.
CANDIDATES = [
    "Out until Monday, being fed by my mum like I never moved out. "
    "Urgent? Text me \u2014 I'll answer between second helpings.",
    "Out until Monday, where the sea is louder than my notifications. "
    "If it's truly urgent, text me \u2014 I'll surface.",
    "Out of office until Monday: somewhere my phone is the least "
    "interesting thing in the room. Urgent? Text me.",
    "Away until Monday, collecting the version of me that isn't tired. "
    "Urgent? Text me; I'll be back with both of us.",
    "Out until Monday, doing absolutely nothing, thoroughly. "
    "If it's urgent, text me; if not, it can learn patience too.",
    "Out until Monday, remembering what my family looks like without "
    "a screen between us. Urgent? Text me if you need me.",
]

# Words that make a line feel lived-in rather than templated.
CONCRETE = ("mum", "second helpings", "sea", "notifications", "room",
            "family", "screen", "tired", "nothing")
# A closing beat after the urgent route is where the laugh lands:
# the practical part is done, and the last few words are pure voice.
CLOSING_BEATS = ("second helpings.", "I'll surface.", "patience too.",
                 "both of us.")
# Phrases that flatten a line into corporate boilerplate.
GENERIC = ("limited access", "apologise for any inconvenience",
           "will respond upon my return", "out of office until",
           "please contact", "in my absence")
MAX_CHARS = 120


def score(line):
    """Rank a candidate the way a reader of auto-replies would."""
    points = 0
    # The gate: one line, 1 to 120 characters, readable at a glance.
    if not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        return -1000
    # A usable auto-reply names a return day and an urgent route in.
    if "Monday" in line:
        points += 4
    if "rgent" in line:
        points += 4
    if "ext me" in line:
        points += 3
    # Warmth and voice come from concrete detail, not adjectives.
    points += 2 * sum(word in line for word in CONCRETE)
    # End on the joke, not on the logistics.
    if line.endswith(CLOSING_BEATS):
        points += 3
    # Boilerplate and shouting both cost charm.
    points -= 3 * sum(phrase in line.lower() for phrase in GENERIC)
    points -= 2 * line.count("!")
    # Long enough to carry a joke, short enough for a phone screen.
    if 95 <= len(line) <= 118:
        points += 3
    elif len(line) < 80:
        points -= 2
    return points


def best_line():
    """Pick the highest-scoring candidate; ties keep the earlier line."""
    return max(CANDIDATES, key=score)


def main():
    line = best_line()
    assert 1 <= len(line) <= MAX_CHARS and line.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
