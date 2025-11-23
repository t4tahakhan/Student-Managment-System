import json
import os
from models.student import Student

class Manager:
    def __init__(self, file_path="data/students.json"):
        self.file_path = file_path
        self.students = self.load_students()

    def load_students(self):
        if not os.path.exists(self.file_path):
            return []
        with open(self.file_path, "r") as f:
            data = json.load(f)
            return [Student(**s) for s in data]

    def save_students(self):
        with open(self.file_path, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=4)

    def add_student(self, student):
        self.students.append(student)
        self.save_students()

    def update_student(self, student_id, **kwargs):
        for s in self.students:
            if s.student_id == student_id:
                for key, value in kwargs.items():
                    setattr(s, key, value)
                self.save_students()
                return True
        return False

    def delete_student(self, student_id):
        self.students = [s for s in self.students if s.student_id != student_id]
        self.save_students()

    def list_students(self):
        return self.students
