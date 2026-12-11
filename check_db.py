from tempfile import TemporaryDirectory
from workout_db import WorkoutDB

with TemporaryDirectory() as folder:
    db = WorkoutDB(folder + "/test.sqlite3")
    db.create_table()

    db.add("Squat", "2026-10-05", 10, "lbs")
    db.add("Squat", "2026-10-12", 20, "lbs")

    # SELF-CHECK 1: two added sessions produce two rows.
    assert db.count() == 2, "Expected 2 test sessions"

    # SELF-CHECK 2: the Adapter preserves dates and weights.
    expected = {
        "Squat": [
            ("2026-10-05", 10.0),
            ("2026-10-12", 20.0)
        ]
    }
    assert db.sessions_by_exercise("lbs") == expected, "Adapter result is incorrect"

    print("Both database SELF-CHECKs passed")