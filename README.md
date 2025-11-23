# Student Management System (CRUD with JSON/CSV & Streamlit)

## Overview
This project is a **Student Management System** built with Python, Object-Oriented Programming (OOP), and Streamlit.  
It supports full CRUD functionality:  

- Add Student  
- Update Student  
- Delete Student  
- List Students  
- Search / Filter Students  

Data can be stored in **JSON** or **CSV** format.

## Project Structure

student_management_system/
│
├── models/
│ └── student.py # Student class (data model)
│
├── services/
│ └── manager.py # StudentManager class (CRUD logic + storage)
│
├── ui/
│ └── app.py # Streamlit user interface
│
├── data/
│ └── students.json / students.csv # Data storage
│
└── README.md


## How the System Works

### 1. Student Class (Model Layer)
- **Located in:** `models/student.py`  
- Stores student data: `id`, `name`, `age`, `grade`, `performance`  
- Can:  
  - Convert to dictionary (`to_dict()`)  
  - Be created from dictionary (`from_dict()`)

### 2. StudentManager Class (Service Layer)
- **Located in:** `services/manager.py`  
- Handles:  
  - Loading data from file  
  - Saving data to file  
  - Creating, updating, deleting students  
  - Searching/filtering students  
- Uses **composition**, not inheritance:  
  - StudentManager **HAS MANY** Students  
  - It does **NOT** inherit from Student

### 3. Streamlit App (UI Layer)
- **Located in:** `ui/app.py`  
- Features:  
  - Sidebar menu  
  - Forms to add, update, delete students  
  - Table to show students  
  - Search filters  
- User interacts only with the UI, not the raw code

## Setup Instructions
1. **Install Python** (Python 3.8+ recommended):  
```bash
python --version


