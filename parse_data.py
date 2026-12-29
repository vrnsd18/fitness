"""Turn a Google Takeout export into fit_data.json.

Usage:
    uv run parse_data.py [folder]

`folder` is your unzipped Takeout folder, or any folder that contains it.
Without one, this looks inside the project folder.
"""

import csv
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
OUTPUT = PROJECT / "fit_data.json"

# folders to leave out when searching the project folder itself
SKIP = {".venv", "sample_export"}


def daily_totals(folder, prefix, column):
    """Add up `column` in every <prefix>YYYY-MM-DD.csv file under `folder`."""
    # empty dict to store date -> total
    totals = {}

    # rglob looks in every subfolder, so the export's exact layout doesn't matter
    for filepath in sorted(folder.rglob(f"{prefix}*.csv")):
        if folder == PROJECT and SKIP & set(filepath.relative_to(folder).parts):
            continue

        # extract the date from the filename e.g. "2026-06-01"
        date = filepath.stem.removeprefix(prefix)

        # open the file, read it as a dictionary and add up the column
        with open(filepath, newline="", encoding="utf-8-sig") as f:
            total = sum(float(row[column]) for row in csv.DictReader(f) if row[column])

        # if two exports cover the same day, keep the more complete one
        totals[date] = max(total, totals.get(date, 0))

    return totals


def fit_data(folder):
    steps = daily_totals(folder, "steps_", "steps")
    calories = daily_totals(folder, "active_energy_burned_", "Kilocalories")

    # get all unique dates from both dicts
    return {
        date: {
            "steps": steps.get(date, 0),
            "active_energy_burned_kcal": calories.get(date, 0),
        }
        for date in sorted(steps.keys() | calories.keys())
    }


def main():
    folder = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else PROJECT
    if not folder.is_dir():
        sys.exit(f"There's no folder at {folder}")

    days = fit_data(folder)
    if not days:
        sys.exit(
            f"No activity files found in {folder}.\n"
            "Unzip your Google Takeout export first. It should contain files named like "
            "steps_2026-06-01.csv."
        )

    OUTPUT.write_text(json.dumps(days, indent=2), encoding="utf-8")
    print(f"Saved {len(days)} days, {min(days)} to {max(days)}, in {OUTPUT}")


if __name__ == "__main__":
    main()
