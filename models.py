"""
Data models for the student management system.
"""

from datetime import datetime


class Student:
    """Student model representing a student entity."""
    
    def __init__(self, student_id, name, age, email):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.email = email
    
    def __str__(self):
        return f"Student(ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Email: {self.email})"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'age': self.age,
            'email': self.email
        }


class Instructor:
    """Instructor model representing an instructor entity."""
    
    def __init__(self, instructor_id, name, email, department):
        self.instructor_id = instructor_id
        self.name = name
        self.email = email
        self.department = department
    
    def __str__(self):
        return f"Instructor(ID: {self.instructor_id}, Name: {self.name}, Department: {self.department})"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'instructor_id': self.instructor_id,
            'name': self.name,
            'email': self.email,
            'department': self.department
        }


class Course:
    """Course model representing a course entity."""
    
    def __init__(self, course_id, course_name, course_code, instructor_id, instructor_name=None):
        self.course_id = course_id
        self.course_name = course_name
        self.course_code = course_code
        self.instructor_id = instructor_id
        self.instructor_name = instructor_name
    
    def __str__(self):
        instructor_info = f", Instructor: {self.instructor_name}" if self.instructor_name else ""
        return f"Course(ID: {self.course_id}, Name: {self.course_name}, Code: {self.course_code}{instructor_info})"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'course_id': self.course_id,
            'course_name': self.course_name,
            'course_code': self.course_code,
            'instructor_id': self.instructor_id,
            'instructor_name': self.instructor_name
        }


class Registration:
    """Registration model representing student course enrollment."""
    
    def __init__(self, registration_id, student_id, course_id, enrollment_date, 
                 student_name=None, course_name=None, instructor_name=None):
        self.registration_id = registration_id
        self.student_id = student_id
        self.course_id = course_id
        self.enrollment_date = enrollment_date
        self.student_name = student_name
        self.course_name = course_name
        self.instructor_name = instructor_name
    
    def __str__(self):
        return f"Registration(ID: {self.registration_id}, Student: {self.student_name}, Course: {self.course_name})"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'registration_id': self.registration_id,
            'student_id': self.student_id,
            'course_id': self.course_id,
            'enrollment_date': self.enrollment_date,
            'student_name': self.student_name,
            'course_name': self.course_name,
            'instructor_name': self.instructor_name
        }
