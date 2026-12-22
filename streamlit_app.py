import requests
import streamlit as st

API = "http://127.0.0.1:8000/students"
st.title("Student Management System")

with st.form("add_student"):
    student_id = st.number_input("ID", value=1, step=1)
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=5, max_value=100, value=18)
    email = st.text_input("Email")
    marks = st.number_input("Marks", min_value=0.0, max_value=100.0)
    submitted = st.form_submit_button("Add Student")

try:
    if submitted:
        data = {"id": student_id, "name": name.strip(), "age": age,
                "email": email.strip(), "marks": marks}
        response = requests.post(API, json=data, timeout=5)
        if response.ok:
            st.success("Student added successfully.")
        elif response.status_code == 422:
            st.error(response.json()["detail"][0]["msg"])
        else:
            st.error(response.json().get("detail", "Could not add student."))

    with st.form("delete_student"):
        delete_id = st.number_input("Student ID to delete", value=1, step=1)
        if st.form_submit_button("Delete Student"):
            result = requests.delete(f"{API}/{delete_id}", timeout=5)
            if result.ok:
                st.success("Student deleted.")
            elif result.status_code == 404:
                st.error("Student not found.")
            else:
                st.error("Could not delete student.")

    response = requests.get(API, timeout=5)
    response.raise_for_status()
    students = response.json()
    if students:
        st.table(students)
        average = sum(s["marks"] for s in students) / len(students)
        st.metric("Average marks", f"{average:.2f}")
    else:
        st.info("No students found.")
except requests.RequestException:
    st.error("Check that the FastAPI server is running.")
