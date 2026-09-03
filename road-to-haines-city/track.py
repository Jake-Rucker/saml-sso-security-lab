#!/usr/bin/env python3
"""Road to Haines City — mileage tracker.

Reads rides.csv, computes cumulative progress and per-ride intensity metrics,
and regenerates README.md. Add a ride by appending one row to rides.csv,
then run: python3 track.py
"""

import csv
import datetime
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "rides.csv")
OUT_PATH = os.path.join(HERE, "README.md")

# Goal distance, in miles. Assumption: driving route Oxford, OH -> Haines City, FL.
# Change this one number if the goal is different.
GOAL_MILES = 985.0
GOAL_LABEL = "Oxford, OH -> Haines City, FL (road route)"

# Rides per week you actually expect to do. Drives the projected finish date.
RIDES_PER_WEEK = 3.0


def parse_time(hms):
    """'44:47' or '1:04:47' -> seconds."""
    parts = [int(p) for p in hms.split(":")]
    seconds = 0
    for part in parts:
        seconds = seconds * 60 + part
    return seconds


def load_rides():
    with open(CSV_PATH, newline="") as fh:
        return list(csv.DictReader(fh))


def ride_metrics(ride):
    seconds = parse_time(ride["time"])
    watts_avg = float(ride["watts_avg"])
    watts_max = float(ride["watts_max"])
    bpm_avg = float(ride["bpm_avg"])
    bpm_max = float(ride["bpm_max"])

    kj = watts_avg * seconds / 1000.0
    return {
        "seconds": seconds,
        # Work in kJ. Human pedaling efficiency (~22-25%) makes kJ ~= kcal burned.
        "kj": kj,
        "kcal": kj,
        # Watts per heartbeat. Track this across rides: rising = aerobic fitness gain.
        "efficiency_factor": watts_avg / bpm_avg,
        # How spiky the ride was. ~1.3 = steady, >2.0 = surges/hills/sprints.
        "surge_ratio": watts_max / watts_avg,
        "pct_hr_max": 100.0 * bpm_avg / bpm_max,
    }


def tss(watts_avg, seconds, ftp):
    """Approximate TSS from average power. Real TSS uses normalized power from the
    full power stream, which a lap-summary photo does not give you. Treat as a range."""
    intensity = watts_avg / ftp
    return 100.0 * (seconds * watts_avg * intensity) / (ftp * 3600.0)


def main():
    rides = load_rides()
    total_miles = sum(float(r["miles"]) for r in rides)
    total_seconds = sum(parse_time(r["time"]) for r in rides)
    total_kj = sum(ride_metrics(r)["kj"] for r in rides)

    remaining = GOAL_MILES - total_miles
    pct = 100.0 * total_miles / GOAL_MILES
    avg_ride = total_miles / len(rides) if rides else 0.0
    rides_left = remaining / avg_ride if avg_ride else 0.0
    weeks_left = rides_left / RIDES_PER_WEEK if RIDES_PER_WEEK else 0.0
    finish = datetime.date.today() + datetime.timedelta(weeks=weeks_left)

    bar_width = 40
    filled = int(round(bar_width * pct / 100.0))
    bar = "#" * filled + "." * (bar_width - filled)

    lines = []
    lines.append("# Road to Haines City")
    lines.append("")
    lines.append(f"Goal: **{GOAL_MILES:,.0f} mi** — {GOAL_LABEL}")
    lines.append("")
    lines.append("```")
    lines.append(f"[{bar}] {pct:.2f}%")
    lines.append("```")
    lines.append("")
    lines.append("| | |")
    lines.append("|---|---|")
    lines.append(f"| Miles logged | {total_miles:,.2f} |")
    lines.append(f"| Miles remaining | {remaining:,.2f} |")
    lines.append(f"| Rides logged | {len(rides)} |")
    lines.append(f"| Time in saddle | {total_seconds // 3600}h {(total_seconds % 3600) // 60}m |")
    lines.append(f"| Total work | {total_kj:,.0f} kJ (~{total_kj:,.0f} kcal) |")
    lines.append(f"| Avg ride distance | {avg_ride:,.2f} mi |")
    lines.append(f"| Rides left at current avg | {rides_left:,.0f} |")
    lines.append(f"| Projected finish at {RIDES_PER_WEEK:g}/week | {finish.isoformat()} |")
    lines.append("")
    lines.append("## Ride log")
    lines.append("")
    lines.append("| Date | Source | Time | Miles | Avg mph | Max mph | Avg W | Max W | Avg bpm | Max bpm | kJ | W/bpm | Surge |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rides:
        m = ride_metrics(r)
        lines.append(
            f"| {r['date']} | {r['source']} | {r['time']} | {float(r['miles']):.2f} | "
            f"{r['mph_avg']} | {r['mph_max']} | {r['watts_avg']} | {r['watts_max']} | "
            f"{r['bpm_avg']} | {r['bpm_max']} | {m['kj']:.0f} | "
            f"{m['efficiency_factor']:.2f} | {m['surge_ratio']:.2f}x |"
        )
    lines.append("")
    lines.append("## Intensity read (latest ride)")
    lines.append("")
    if rides:
        last = rides[-1]
        m = ride_metrics(last)
        lines.append(f"- Avg HR was **{m['pct_hr_max']:.0f}% of the max recorded on this ride** — tempo, not threshold.")
        lines.append(f"- Peak power was **{m['surge_ratio']:.2f}x** the average: this was a surging ride (hills or sprints), not steady state.")
        lines.append(f"- Efficiency factor **{m['efficiency_factor']:.2f} W/bpm**. This is the number worth tracking. If it climbs at the same heart rate, you are getting fitter.")
        lines.append("- TSS estimate depends on an FTP you have not tested:")
        for ftp in (200, 220, 250):
            lines.append(
                f"  - FTP {ftp} W -> IF {float(last['watts_avg']) / ftp:.2f}, "
                f"~{tss(float(last['watts_avg']), m['seconds'], ftp):.0f} TSS"
            )
        lines.append("")
        lines.append("Notes and caveats live in `NOTES.md`.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("Add a ride: append a row to `rides.csv`, then run `python3 track.py`.")
    lines.append("")

    with open(OUT_PATH, "w") as fh:
        fh.write("\n".join(lines))
    print(f"wrote {OUT_PATH}: {total_miles:.2f}/{GOAL_MILES:.0f} mi ({pct:.2f}%)")


if __name__ == "__main__":
    main()
