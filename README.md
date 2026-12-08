# Last Walk — The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/gdd-sys/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/gdd-sys/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for the [make.fun](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
bounty “u-stephenc98-the-hundred-play-pitch-jam-03cea4bd” — The Hundred-Play Pitch Jam.

## The pitch

**Name: Last Walk**

**Hook:** The last dog walker in a zombie city, where every dog you rescue is a leash, a liability, and a lifeline.

**Core loop:** Leash up, pick a route through one block, dodge shamblers, snatch treats, and get every dog home before the streetlights die.

**Why replay:** Each run deals new dogs with different speeds, fears, and smells they chase, reshuffles the streets, and changes the weather that speeds or slows the dead — and every dog you save waits at home for its next walk.

## How it works

`main.py` writes exactly that four-line pitch (89 words, 490 characters) to
`/output/entry.txt`. The output is deterministic — the same bytes on every
run. No network, no dependencies, no files outside this repository. Set the
`ENTRY_OUTPUT` environment variable to write the entry somewhere else for a
local test run.

```sh
python3 main.py
```
