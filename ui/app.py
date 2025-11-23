import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from models.student import Student
from services.manager import Manager

manager = Manager()

st.title("Student Management System")

menu = ["Add Student", "Update Student", "Delete Student", "List Students"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Student":
    st.subheader("Add New Student")
    student_id = st.text_input("Student ID")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, max_value=100)
    grade = st.text_input("Grade")
    performance = st.text_input("Performance")
    
    if st.button("Add Student"):
        new_student = Student(student_id, name, age, grade, performance)
        manager.add_student(new_student)
        st.success(f"Student {name} added successfully!")

elif choice == "Update Student":
    st.subheader("Update Student Info")
    student_id = st.text_input("Enter Student ID to Update")
    name = st.text_input("New Name")
    age = st.number_input("New Age", min_value=0, max_value=100)
    grade = st.text_input("New Grade")
    performance = st.text_input("New Performance")
    
    if st.button("Update Student"):
        updated = manager.update_student(student_id, name=name, age=age, grade=grade, performance=performance)
        if updated:
            st.success("Student updated successfully!")
        else:
            st.error("Student not found.")

elif choice == "Delete Student":
    st.subheader("Delete Student")
    student_id = st.text_input("Enter Student ID to Delete")
    if st.button("Delete"):
        manager.delete_student(student_id)
        st.success("Student deleted successfully!")

elif choice == "List Students":
    st.subheader("All Students")
    students = manager.list_students()
    for s in students:
        st.write(s.to_dict())
