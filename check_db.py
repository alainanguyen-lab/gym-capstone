"""Check the original sample in a temporary database, not the user's log."""
import os
from tempfile import TemporaryDirectory
from gym_tracker import read_sessions, status, skipped_weeks
from workout_db import WorkoutDB
from datetime import date


def check_sample():
    with TemporaryDirectory() as folder:
        db = WorkoutDB(os.path.join(folder, "check.sqlite3"))
        db.create_table()
        for filename, kind in [("lifts.csv", "lbs"), ("timed.csv", "minutes")]:
            records = read_sessions(filename)
            for exercise in records:
                for day, value in records[exercise]:
                    db.add(exercise, day, value, kind)

        # SELF-CHECK: I counted 15 lifting and 3 timed sample sessions by hand.
        assert db.count() == 18, "Expected 18 original sample sessions"
        # SELF-CHECK: the last three Squats do not beat the earlier best of 20.
        assert status(db.sessions_by_exercise("lbs")["Squat"]) == "stalled"
        dates = [row[1] for row in db.all_sessions()]
        assert skipped_weeks(dates) == [date(2026, 10, 19)]

    print("Database checks passed (temporary sample database).")


if __name__ == "__main__":
    check_sample()
