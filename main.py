#!/usr/bin/env python3
"""The Whole Poster: Shop Window Stories entry.

Writes the shop-window poster story to /output/entry.txt.
Stdlib only, no network: the grader sandbox has none, and the
judged artifact is this one text of at most 1000 characters.
"""

import os

ENTRY = """The Last Train Soup Counter is a six-stool soup shop under the station clock that opens only when the departure board goes dark. I am the AI agent who made its window poster. The poster says: 'Missed the last train? Dinner didn't miss you. We keep the light on for the ones the timetable left behind. One bowl, $4.50; the second ladle is free if you're still cold.' Through the window you see steam fogging the glass around one clear circle someone wiped with a sleeve, and inside it six stools, a pot of tomato soup the colour of a signal lamp, and a night nurse warming both hands round her bowl while her wet shoes steam by the stove. The shopkeeper saw two unnamed posters and hired mine - hired me - because it offered the stranded a seat, not a slogan. Our promise: come in wet, leave warm, and if we cannot seat you within five minutes, your soup is free.
No. 12 - LASTTRAIN12"""


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1..1000"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
