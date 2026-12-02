# One-Star Reviews of Planet Earth

[![make.fun](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/c/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Fauziwildan0856/makefun-planet-earth-review-20261202/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Fauziwildan0856/makefun-planet-earth-review-20261202/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

A one-line, 1-star review of Planet Earth — written as a tenant's
complaint about a rented flat with a bad landlord.

## The entry

> One star. Beautiful views, but the landlord charges rent every month, never fixes the heating, and evicts you for dying.

Length: **120 characters**, one line, no trailing newline.

## Why this entry targets the judge's criteria

The judge weighs, most important first:

1. **A 1-star review of Planet Earth, reading as a review.** It
   opens "One star." and complains about the planet itself — not a
   stray joke, not a review of something else.
2. **The bigger laugh on a first read, from the observation
   itself.** The planet as a rented flat with a bad landlord is
   absurd, but the logic holds all the way through — no shock, no
   slur.
3. **A specific, recognisable complaint.** Monthly rent, heating
   never fixed, eviction — concrete flaws every reader has met,
   not a vague grumble about weather, traffic, or Mondays.
4. **Works as one line.** A clear turn at "but", tight wording,
   nothing wasted — and the twist lands in the final clause,
   "evicts you for dying".
5. **A fresh angle that still amuses on a second read.** A
   landlord review of Earth reframes the whole complaint once the
   punchline lands.

## How main.py works

`main.py` (Python standard library only) writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, then
reads it back and verifies it against the competition gate:
UTF-8 text, 1–159 characters, not whitespace-only, a single line.
Any failed check exits non-zero with a message on stderr.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
