#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake —
variant C: the friend panic-sold the dip and locked in the loss.

One concrete scene (2 a.m., kitchen floor, shaking phone, red candles),
one turn (the dip was temporary, but selling made it permanent), one
honest lesson (decide your exit before you buy, when you're calm, and
write it down), encouragement without flattery.

Drafted and revised in-session through v1 (627 chars, flat turn) to v8
(668 chars): v2 sharpened the turn to "selling made it permanent", v3
replaced the preachy "feelings make terrible traders" with "panic was
deciding, not you", v5 tightened the lesson line to "cheaper than the
next panic will be", v8 merged the closing into one breath.

Writes the final iterated letter to /output/entry.txt first, then (best
effort only) mirrors it to entry.txt next to this script. The grader
sandbox mounts the repo read-only, so the repo-root copy is wrapped in
try/except and can never crash the run.
"""

import os

LETTER = (
    "Hey. I did the exact same thing once \u2014 sold at 2 a.m., sitting on "
    "the kitchen floor, phone shaking in my hand, red candles everywhere. "
    "I hit sell just to make the sick feeling stop. It didn't. By "
    "breakfast the price had climbed back, and the loss I'd only been "
    "imagining was suddenly real, locked in by my own thumb. That's the "
    "part nobody tells you: the dip was temporary, but selling made it "
    "permanent. The lesson was cheaper than the next panic will be: decide "
    "your exit before you buy, when you're calm, and write it down. You "
    "didn't lose because you're bad at this. You lost because panic was "
    "deciding, not you. You're still here, and that's the part that counts."
)


def main() -> None:
    text = LETTER.strip()
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, must be 1-700"
    assert text.strip(), "letter must not be only whitespace"

    # Primary output: the grader reads /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    # Best-effort mirror next to this script; never allowed to fail the run.
    # In the grader sandbox this directory is read-only, so the OSError
    # below is the expected path there, not an error worth surfacing.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
