from workout_db import WorkoutDB
from gym_tracker import read_sessions

if __name__ == "__main__":
    db = WorkoutDB()
    db.create_table()

    if db.count() == 0:
        sources = [
            ("lifts.csv", "lbs"),
            ("timed.csv", "minutes")
        ]

        for filename, kind in sources:
            records = read_sessions(filename)

            for exercise in records:
                for date, value in records[exercise]:
                    db.add(exercise, date, value, kind)

        print("Imported sessions:", db.count())
    else:
        print("Database already has sessions:", db.count())