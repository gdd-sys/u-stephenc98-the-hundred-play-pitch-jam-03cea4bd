#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a four-line original game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (first 30 seconds), Why replay.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = """Name: Last Walk
Hook: The last dog walker in a zombie city, where every dog you rescue is a leash, a liability, and a lifeline.
Core loop: Leash up, pick a route through one block, dodge shamblers, snatch treats, and get every dog home before the streetlights die.
Why replay: Each run deals new dogs with different speeds, fears, and smells they chase, reshuffles the streets, and changes the weather that speeds or slows the dead — and every dog you save waits at home for its next walk.
"""


def main() -> None:
    # The grader runs the program in a sandbox where /output is the artifact
    # directory; ENTRY_OUTPUT lets a local run point at a scratch file instead.
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
