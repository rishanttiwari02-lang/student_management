# Student Management System

Add, view and delete students and see the average marks. FastAPI uses Pydantic to validate student data and SQLite to store it in students.db.

## Run the project

Use Python 3.10 or later. Open two terminals in the student_management folder.

In the first terminal, install the packages and start the API.

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API.

In the second terminal, use the same Python environment and start Streamlit.

```bash
python -m streamlit run streamlit_app.py
```

Open http://localhost:8501. Enter a unique ID, a name of at least two characters, age from 5 to 100, email and marks from 0 to 100. Click Add Student to update the table and average. To remove a record, enter its ID and click Delete Student.
