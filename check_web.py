"""Exercise the Flask form with a disposable database; keep real data intact."""
import os
from tempfile import TemporaryDirectory
import app as web
from gym_tracker import read_sessions, status, skipped_weeks
from workout_db import WorkoutDB


def check_web():
    original_db = web.db
    try:
        with TemporaryDirectory() as folder:
            db = WorkoutDB(os.path.join(folder, "web-check.sqlite3"))
            db.create_table()
            for filename, kind in [("lifts.csv", "lbs"), ("timed.csv", "minutes")]:
                for exercise, sessions in read_sessions(filename).items():
                    for day, value in sessions:
                        db.add(exercise, day, value, kind)
            web.db = db
            client = web.app.test_client()
            for path in ("/", "/status", "/progress", "/skipped"):
                assert client.get(path).status_code == 200
            assert b"2026-10-19" in client.get("/skipped").data

            response = client.post("/sessions", data={
                "exercise": "Squat", "date": "2026-10-27", "value": "25", "kind": "lbs"
            })
            assert response.status_code == 302
            assert db.count() == 19
            client.get(response.location)
            client.get(response.location)
            assert db.count() == 19, "Refreshing GET must not repeat the save"
            assert status(db.sessions_by_exercise("lbs")["Squat"]) == "stronger"
            assert ("Squat", 10.0, 25.0, 15.0) in db.progress()
            assert b"stronger" in client.get("/status").data
            assert b"15.0" in client.get("/progress").data

            response = client.post("/sessions", data={
                "exercise": "Abs", "date": "2026-10-21", "value": "20", "kind": "minutes"
            })
            assert response.status_code == 302
            assert skipped_weeks([row[1] for row in db.all_sessions()]) == []
            assert b"Week starting 2026-10-19" not in client.get("/skipped").data
            assert b"Total sessions: 20" in client.get("/").data
            assert WorkoutDB(db.path).count() == 20, "Saves must persist after reconnecting"

            valid = {"exercise": "Squat", "date": "2026-10-28", "value": "30", "kind": "lbs"}
            for field, bad in [("exercise", "   "), ("date", "2026-02-30"),
                               ("value", "-5"), ("value", "0"), ("value", "abc"),
                               ("value", "nan"), ("value", "inf"), ("kind", "kg")]:
                form = dict(valid)
                form[field] = bad
                response = client.post("/sessions", data=form)
                assert response.status_code == 400, (field, bad)
                assert db.count() == 20, "Invalid input must not be saved"
                assert b'role="alert"' in response.data

            # Exercise names with quotes are passed as SQL parameters and escaped in HTML.
            form = dict(valid)
            form["exercise"] = "O'Brien <test>"
            assert client.post("/sessions", data=form).status_code == 302
            assert b"&lt;test&gt;" in client.get("/").data
    finally:
        web.db = original_db
    print("Web checks passed: save, redirect, persistence, all pages, and invalid inputs.")


if __name__ == "__main__":
    check_web()
