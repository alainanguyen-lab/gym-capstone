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


# Load weights and minutes separately.
lifts = read_sessions("lifts.csv")
timed = read_sessions("timed.csv")


# SELF-CHECK 1: Squat has five sessions in the sample data.
assert len(lifts["Squat"]) == 5, "Squat should have 5 sessions"

# SELF-CHECK 2: Squat is stalled, as checked by hand.
assert status(lifts["Squat"]) == "stalled", "Squat should be stalled"

print("Both SELF-CHECKs passed")


# Question 1
print("\nQuestion 1: What is the status of each lift?")

for exercise in lifts:
    print(exercise, ":", status(lifts[exercise]))


# Question 2
print("\nQuestion 2: How much has each lift changed?")

for exercise in lifts:
    sessions = lifts[exercise]
    first = sessions[0][1]
    latest = sessions[-1][1]
    change = latest - first

    print(exercise, ":", change, "lbs")


# Question 3
print("\nQuestion 3: Which weeks have no recorded sessions?")

all_dates = []

for records in [lifts, timed]:
    for exercise in records:
        for date_text, value in records[exercise]:
            day = datetime.strptime(date_text, "%Y-%m-%d").date()
            all_dates.append(day)

week = min(all_dates)
week = week - timedelta(days=week.weekday())
last_date = max(all_dates)

while week <= last_date:
    next_week = week + timedelta(days=7)

    if not any(week <= day < next_week for day in all_dates):
        sunday = week + timedelta(days=6)
        print(week, "to", sunday)

    week = next_week