from datetime import datetime
from gym_tracker import status, skipped_weeks
from flask import Flask, render_template, request, redirect, url_for
from workout_db import WorkoutDB

app = Flask(__name__)
db = WorkoutDB()
@app.get("/")
def home():
    sessions = db.all_sessions()
    return render_template("index.html", sessions=sessions)
@app.post("/sessions")
def add_session():
    exercise = request.form.get("exercise", "").strip()
    date = request.form.get("date", "").strip()
    value_text = request.form.get("value", "").strip()
    kind = request.form.get("kind", "").strip()
    if not exercise:
        return "Please enter an exercise name.", 400

    if kind not in ["lbs", "minutes"]:
        return "Please choose lbs or minutes.", 400
    try:
        datetime.strptime(date, "%Y-%m-%d")
        value = float(value_text)
    except ValueError:
        return "Please enter a valid date and number.", 400
    if not 0 < value < float("inf"):
        return "Please enter a positive, finite number.", 400
    db.add(exercise, date, value, kind)
    return redirect(url_for("home"))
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