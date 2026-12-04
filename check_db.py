from workout_db import WorkoutDB

db = WorkoutDB()
sessions = db.all_sessions()

# SELF-CHECK: the proposal sample contains 18 sessions.
assert len(sessions) == 18, "Expected 18 sample sessions"

print("Database check passed")
print(sessions[0])