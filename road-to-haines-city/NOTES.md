# Notes: data source, brand, and what these numbers are worth

## The bike

The screen is an **Expresso** interactive bike (Expresso HD / Expresso GO, made by
Interactive Fitness, distributed by HUR Solutions). Identified from the UI, not from
a logo — the logo is not visible in the photo. The tells:

- "SEASON LEADERBOARD" with **WORLDWIDE** and **TEAM** tabs. Expresso runs seasons,
  team leaderboards (up to 32 riders), and worldwide rankings filterable by age/gender.
  No other gym bike uses that exact three-way split.
- "LAP SUMMARY" on a lap of a 3D outdoor road course with a rider avatar and a minimap
  showing other riders as colored dots. Expresso's product is 40+ virtual road courses,
  1–20 miles, plus HIIT games.
- "Guest" in the corner — Expresso's unauthenticated mode.

Confidence: high on Expresso, ~85%. Peloton, Echelon, Keiser, and Technogym all use
different terminology and none of them run "season" leaderboards split worldwide/team.

## What "Guest" cost you

You rode as a guest. That means:

1. The ride is **not saved to any account**. It is not on expresso.com, not syncing to
   Strava, not counting toward a season rank.
2. "Unable To Retrieve Leaderboards" is consistent with that — no rider identity, and/or
   the bike lost its network connection.
3. **This photo is the only record of the ride.** That is the entire reason this tracker
   exists.

Fix: make an Expresso account and log in on the bike before you start pedaling.

## Caveats on the numbers

- **Power is not lab-calibrated.** Expresso's wattage is internally consistent enough to
  compare one Expresso ride to another Expresso ride. Do not compare 187 W here against
  187 W on a Peloton, a Wahoo, or a real crank power meter — the offsets between brands
  can be 10–20%.
- **202 max bpm is suspicious.** If you are ~20, age-predicted max HR is ~200, so 202 is
  either a genuine all-out max or a sensor spike. Gym contact-grip HR sensors spike
  constantly. If you were not seeing spots, treat 202 as noise and the ride as easier
  than the percentages suggest.
- **TSS is an estimate.** Real TSS needs normalized power from the full power stream. A
  lap-summary photo gives only the average. The range in README.md is the honest answer.
- **kJ ~= kcal** is the standard cycling shortcut (human pedaling efficiency ~22–25%
  cancels the joule-to-calorie conversion). It is an approximation, not a measurement.
- **Ride date is assumed** to be the date this was logged.

## The one number to actually track

**Efficiency factor: average watts / average heart rate.** This ride: 1.26 W/bpm.

Ignore the leaderboard. If that number goes up over the next two months at the same
perceived effort, your aerobic engine is improving. If it is flat, your training is not
working. Everything else on that screen is scenery.

## Next: test your FTP

Every intensity number above is a range because you have no FTP. Fix it with a 20-minute
test: warm up 15 min, ride as hard as you can hold for 20 min, take the average power and
multiply by 0.95. Redo it every 6–8 weeks. Then TSS becomes a real number instead of
three guesses.
