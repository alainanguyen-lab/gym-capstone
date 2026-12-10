# Gym Progress Tracker

Local only for Milestone 2; deployment is planned for the final package.
The app uses sample workout data from my capstone proposal.

## Run locally
1. Install Python 3 and Flask: `python -m pip install flask`
2. Open a terminal in the project folder.
3. Run `python migrate.py` to create and seed the SQLite database.
4. Run `python -m flask --app app run`.
5. Open http://127.0.0.1:5000/

## Pages to visit
- Home: view recorded sessions and use Save session to log a workout.
  Enter an exercise, a valid date, a positive value, and lbs or minutes.
  Saving redirects home; status, progress, and missing weeks read the updated database.
- View exercise status: see each lift's status.
- View lifting progress: compare first and latest weights.
- View weeks with no recorded sessions: find missing weeks.
- Use Back to sessions to return home.

## Checks and design
Run `python check_db.py` to check the original 18-session sample in a temporary database.
It never changes your workout log, and still passes after you add sessions.
Run `python check_web.py` to test saving, validation, persistence, and updated pages in a temporary database.
WorkoutDB is a Facade for SQLite access.
sessions_by_exercise is an Adapter from database rows to session lists.
To rerun the Milestone 1 analysis, open milestone1.ipynb, Restart and Run All.

## Feedback changes for the final package
- The home-page form calls the existing WorkoutDB.add() through a POST route.
- SQL stays in the model; the five status rules and both patterns are unchanged.
- Dates determine session order, including when logging an older workout.
- Example demo: log Squat on 2026-10-27 at 25 lbs to change its status to stronger.
- Log Abs on 2026-10-21 for 20 minutes to fill the missing week of October 19.
- These examples save real rows to your local log. Use the automated temporary
  database checks for practice without changing your own data.
