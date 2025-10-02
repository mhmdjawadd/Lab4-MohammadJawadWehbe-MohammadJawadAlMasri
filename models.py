import re
import json
from typing import List, Dict, Tuple
class Person:
    def __init__(self, name, age, email):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a non-negative integer.")
        if not self._is_valid_email(email):
            raise ValueError(f"Invalid email format: {email}")

        self.name = name
        self.age = age
        self._email = email  

    def introduce(self):
        return f"Hello, my name is {self.name}, I am {self.age} years old, and my email is {self._email}."

    @staticmethod
    def _is_valid_email(email):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email) is not None

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "email": self._email
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["age"], data["email"])


class Student(Person):
    def __init__(self, name, age, email, student_id):
        super().__init__(name, age, email)
        if not isinstance(student_id, str) or not student_id.strip():
            raise ValueError("Student ID must be a non-empty string.")
        self.student_id = student_id
        self.registered_courses = []

    def register_course(self, course):
        if not isinstance(course, str) or not course.strip():
            raise ValueError("Course name must be a valid non-empty string.")
        self.registered_courses.append(course)

    def to_dict(self):
        return {
            **super().to_dict(),
            "student_id": self.student_id,
            "registered_courses": self.registered_courses
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["name"], data["age"], data["email"], data["student_id"])
        student.registered_courses = data.get("registered_courses", [])
        return student


class Instructor(Person):
    def __init__(self, name, age, email, instructor_id):
        super().__init__(name, age, email)
        if not isinstance(instructor_id, str) or not instructor_id.strip():
            raise ValueError("Instructor ID must be a non-empty string.")
        self.instructor_id = instructor_id
        self.assigned_courses = []

    def assign_course(self, course):
        if not isinstance(course, str) or not course.strip():
            raise ValueError("Course name must be a valid non-empty string.")
        self.assigned_courses.append(course)

    def to_dict(self):
        return {
            **super().to_dict(),
            "instructor_id": self.instructor_id,
            "assigned_courses": self.assigned_courses
        }

    @classmethod
    def from_dict(cls, data):
        instructor = cls(data["name"], data["age"], data["email"], data["instructor_id"])
        instructor.assigned_courses = data.get("assigned_courses", [])
        return instructor


class Course:
    def __init__(self, course_name, course_id, instructor):
        if not isinstance(course_name, str) or not course_name.strip():
            raise ValueError("Course name must be a non-empty string.")
        if not isinstance(course_id, str) or not course_id.strip():
            raise ValueError("Course ID must be a non-empty string.")
        if not isinstance(instructor, Instructor):
            raise ValueError("Instructor must be a valid Instructor object.")

        self.course_name = course_name
        self.course_id = course_id
        self.instructor = instructor
        self.enrolled_students = []

    def add_student(self, student):
        if not isinstance(student, Student):
            raise ValueError("Enrolled student must be a valid Student object.")
        self.enrolled_students.append(student)

    def to_dict(self):
        return {
            "course_name": self.course_name,
            "course_id": self.course_id,
            "instructor": self.instructor.to_dict(),
            "enrolled_students": [s.to_dict() for s in self.enrolled_students]
        }

    @classmethod
    def from_dict(cls, data):
        instructor = Instructor.from_dict(data["instructor"])
        course = cls(data["course_name"], data["course_id"], instructor)
        course.enrolled_students = [Student.from_dict(s) for s in data.get("enrolled_students", [])]
        return course

    

def save_to_file(obj, filename):
    with open(filename, "w") as f:
        json.dump(obj.to_dict(), f, indent=4)

def load_from_file(filename, cls):
    with open(filename, "r") as f:
        data = json.load(f)
        return cls.from_dict(data)
    


