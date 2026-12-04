import os
from datetime import datetime, timedelta

Base = os.path.dirname(os.path.abspath(__file__))


# Read sessions from a data file.
def read_sessions(filename):
    path = os.path.join(Base, "data", filename)
    records = {}

    with open(path) as file:
        header = file.readline()

        for line in file:
            parts = line.strip().split(",")
            exercise = parts[0]
            date = parts[1]
            value = float(parts[2])

            if exercise not in records:
                records[exercise] = []

            records[exercise].append((date, value))

    return records


# Check the five rules in order.
def status(sessions):
    if len(sessions) < 3:
        return "too few"

    w = [x for d, x in sessions]

    if w[-1] > max(w[:-1]):
        return "stronger"

    if len(w) >= 4 and max(w[-3:]) <= max(w[:-3]):
        return "stalled"

    if w[-1] < w[-2]:
        return "dipping"

    return "holding"
def skipped_weeks(date_texts):
    if not date_texts:
        return []

    all_dates = []
    for text in date_texts:
        day = datetime.strptime(text, "%Y-%m-%d").date()
        all_dates.append(day)

    week = min(all_dates)
    week = week - timedelta(days=week.weekday())
    last_date = max(all_dates)
    missing = []

    while week <= last_date:
        next_week = week + timedelta(days=7)

        if not any(week <= day < next_week for day in all_dates):
            missing.append(week)

        week = next_week

    return missing
