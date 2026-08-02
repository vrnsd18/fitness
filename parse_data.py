import csv
import glob
import json

activity_path = '/Users/varun.s/Documents/claude/fitness/Takeout 3/Google Health/Physical Activity_GoogleData'


def parse_steps():
    # empty dict to store date -> total steps
    daily_steps = {}

    # find all files that match the pattern steps_*.csv
    for filepath in glob.glob(f"{activity_path}/steps_*.csv"):

        # extract the date from the filename e.g. "2026-06-01"
        date = filepath.split("steps_")[1].replace(".csv", "")

        # start counting from zero for this file
        total_steps = 0

        # open the file and read it as a dictionary
        with open(filepath) as f:
            reader = csv.DictReader(f)

            # loop through each row and add the steps to the total
            for row in reader:
                total_steps += float(row["steps"])

        # store the total steps for this date
        daily_steps[date] = total_steps

    return daily_steps


def parse_kiloCal():
    # empty dict to store date -> total calories
    daily_kiloCal = {}

    # find all files that match the pattern active_energy_burned_*.csv
    for filepath in glob.glob(f"{activity_path}/active_energy_burned_*.csv"):

        # extract the date from the filename e.g. "2026-06-01"
        date = filepath.split("active_energy_burned_")[1].replace(".csv", "")

        # start counting from zero for this file
        total_kiloCal = 0.00

        # open the file and read it as a dictionary
        with open(filepath) as f:
            reader = csv.DictReader(f)

            # loop through each row and add the calories to the total
            for row in reader:
                total_kiloCal += float(row["Kilocalories"])

        # store the total calories for this date
        daily_kiloCal[date] = total_kiloCal

    return daily_kiloCal


def fit_data():
    steps = parse_steps()
    kiloCal = parse_kiloCal()

    # get all unique dates from both dicts
    all_dates = set(steps.keys()) | set(kiloCal.keys())

    combined = {}
    for date in all_dates:
        combined[date] = {
            "steps": steps.get(date, 0),
            "active_energy_burned_kcal": kiloCal.get(date, 0)
        }

    with open("fit_data.json", "w") as f:
        json.dump(combined, f)


if __name__ == "__main__":
    fit_data()
