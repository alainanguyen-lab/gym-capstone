from gym_tracker import status, skipped_weeks
from flask import Flask, render_template, request, redirect, url_for
from datetime import date
from math import isfinite
from workout_db import WorkoutDB

app = Flask(__name__)
db = WorkoutDB()
@app.get("/")
def home():
    sessions = db.all_sessions()
    return render_template("index.html", sessions=sessions, error=None, form={})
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

@app.post("/sessions")
def add_session():
    # Controller: read and validate the form, then ask the model to save.
    form = request.form
    exercise = form.get("exercise", "").strip()
    date_text = form.get("date", "").strip()
    kind = form.get("kind", "")
    error = None

    try:
        value = float(form.get("value", ""))
        day = date.fromisoformat(date_text)
        if day.isoformat() != date_text:
            raise ValueError("Use YYYY-MM-DD for the date.")
        if not exercise or len(exercise) > 100:
            raise ValueError("Enter an exercise name of 1 to 100 characters.")
        if not isfinite(value) or value <= 0:
            raise ValueError("Enter a positive, finite weight or duration.")
        if kind not in ("lbs", "minutes"):
            raise ValueError("Choose lbs or minutes.")
    except (ValueError, OverflowError):
        error = "Check the exercise name, valid date, positive number, and unit."

    if error:
        return render_template(
            "index.html", sessions=db.all_sessions(), error=error, form=form
        ), 400

    db.add(exercise, date_text, value, kind)
    # Redirect after saving so refreshing the page does not repeat the POST.
    return redirect(url_for("home"))
