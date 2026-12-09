"""Recount the synthetic submissions using the same clock in both terms."""

import csv
from pathlib import Path


def rates(row):
    on_time = int(row["by_original_deadline"])
    within_grace = int(row["after_deadline_through_48h"])
    late = int(row["after_48h"])
    total = on_time + within_grace + late
    grace_hours = int(row["official_grace_hours"])
    if grace_hours not in (0, 48):
        raise ValueError("The available time bins support only 0 or 48 hours of grace.")
    official = on_time + (within_grace if grace_hours == 48 else 0)
    return (
        100 * official / total,
        100 * on_time / total,
        100 * (on_time + within_grace) / total,
    )


with Path(__file__).with_name("submissions.csv").open(newline="") as source:
    by_term = {row["term"]: rates(row) for row in csv.DictReader(source)}

before = by_term["Before"]
pilot = by_term["Pilot"]
print("Rule                     Before      Pilot     Change")
rules = ("Official in each term", "Original deadline", "Deadline plus 48 hours")
for label, old, new in zip(rules, before, pilot):
    print(f"{label:<24} {old:5.0f}%     {new:5.0f}%    {new - old:+3.0f} pp")
