import os
import sqlite3

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "data", "gym.sqlite3")
# Pattern: Facade — one place manages database access.
class WorkoutDB:
    def __init__(self, path=DB_PATH):
        self.path = path
    def run(self, sql, values=()):
        conn = sqlite3.connect(self.path)
        rows = conn.execute(sql, values).fetchall()
        conn.commit()
        conn.close()
        return rows
    def create_table(self):
        self.run("""
            CREATE TABLE IF NOT EXISTS workouts (
                exercise TEXT NOT NULL,
                date TEXT NOT NULL,
                value REAL NOT NULL,
                kind TEXT NOT NULL
            )
        """)
    def add(self, exercise, date, value, kind):
        self.run(
            """INSERT INTO workouts (exercise, date, value, kind)
               VALUES (?, ?, ?, ?)""",
            (exercise, date, value, kind)
        )
    def count(self):
        rows = self.run("SELECT COUNT(*) FROM workouts")
        return rows[0][0]
    def all_sessions(self):
        return self.run("""
            SELECT exercise, date, value, kind
            FROM workouts
            ORDER BY date, rowid
        """)
    # Pattern: Adapter — converts database rows into the dictionary
    # of session lists expected by the existing status() function.
    def sessions_by_exercise(self, kind):
   
        records = {}

        for exercise, date, value, unit in self.all_sessions():
            if unit == kind:
                if exercise not in records:
                    records[exercise] = []

                records[exercise].append((date, value))

        return records
    def progress(self):
        lifts = self.sessions_by_exercise("lbs")
        results = []

        for exercise in lifts:
            sessions = lifts[exercise]
            first = sessions[0][1]
            latest = sessions[-1][1]
            change = latest - first

            results.append((exercise, first, latest, change))

        return results