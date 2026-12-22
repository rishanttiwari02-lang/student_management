from sqlite3 import IntegrityError
from fastapi import FastAPI, HTTPException
from database import connect
from models import Student

app = FastAPI(title="Student Management System")


@app.post("/students", status_code=201)
def add_student(student: Student):
    try:
        with connect() as db:
            db.execute(
                "INSERT INTO students (id, name, age, email, marks) "
                "VALUES (:id, :name, :age, :email, :marks)",
                student.model_dump()
            )
    except IntegrityError:
        raise HTTPException(409, "Student ID already exists")
    return student


@app.get("/students")
def all_students():
    with connect() as db:
        rows = db.execute("SELECT * FROM students ORDER BY id").fetchall()
    return [dict(row) for row in rows]


@app.get("/students/{student_id}")
def get_student(student_id: int):
    with connect() as db:
        row = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if row is None:
        raise HTTPException(404, "Student not found")
    return dict(row)


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with connect() as db:
        result = db.execute("DELETE FROM students WHERE id = ?", (student_id,))
        if result.rowcount == 0:
            raise HTTPException(404, "Student not found")
    return {"message": "Student deleted"}
