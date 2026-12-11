# Gym Progress Tracker

## Live app
https://lannguyen141.pythonanywhere.com

The app is hosted on PythonAnywhere.
The online app and local app use separate SQLite databases.
The app uses sample workout data from my capstone proposal.

## Run locally
1. Install Python 3 and Flask: `python -m pip install flask`
2. Open a terminal in the project folder.
3. Run `python migrate.py` to create and seed the SQLite database.
4. Run `python -m flask --app app run`.
5. Open http://127.0.0.1:5000/

## Pages to visit
- Home: view all recorded sessions and add a workout.
  Enter the exercise name, date, weight or minutes, and unit.
  Click Save workout to save the session in SQLite.
  Status, progress, and missing weeks update from the saved data.
- View exercise status: see each lift's status.
- View lifting progress: compare first and latest weights.
- View weeks with no recorded sessions: find missing weeks.
- Use Back to sessions to return home.

## Checks and design
Run `python check_db.py` to check database insertion and the Adapter.
The checks use a temporary database and do not change your saved workouts.
Expected output: Both database SELF-CHECKs passed
WorkoutDB is a Facade for SQLite access.
sessions_by_exercise is an Adapter from database rows to session lists.
To rerun the Milestone 1 analysis, open milestone1.ipynb, Restart and Run All.