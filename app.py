from gym_tracker import status, skipped_weeks
from flask import Flask, render_template
from workout_db import WorkoutDB

app = Flask(__name__)
db = WorkoutDB()
@app.get("/")
def home():
    sessions = db.all_sessions()
    return render_template("index.html", sessions=sessions)
@app.get("/status")
def show_status():
    lifts = db.sessions_by_exercise("lbs")
    results = []

    for exercise in lifts:
        label = status(lifts[exercise])
        results.append((exercise, label))

    return render_template("status.html", results=results)
@app.get("/skipped")
def show_skipped():
    sessions = db.all_sessions()
    dates = []

    for exercise, date, value, kind in sessions:
        dates.append(date)

    weeks = skipped_weeks(dates)
    return render_template("skipped.html", weeks=weeks)
@app.get("/progress")
def show_progress():
    results = db.progress()
    return render_template("progress.html", results=results)