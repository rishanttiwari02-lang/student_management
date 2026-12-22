import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB = Path(__file__).with_name("students.db")


@contextmanager
def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    try:
        with db:
            yield db
    finally:
        db.close()


with connect() as db:
    db.execute("""CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        email TEXT NOT NULL,
        marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
    )""")
