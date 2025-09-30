"""
Database module for the student management system.
Handles database connection and operations for students, instructors, courses, and registrations.
"""

import sqlite3
import os


class Database:
    """Database handler for the student management system."""
    
    def __init__(self, db_name="school.db"):
        """Initialize database connection and create tables if they don't exist."""
        self.db_path = os.path.join(os.path.dirname(__file__), db_name)
        self.connection = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Establish connection to the database."""
        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()
        # Enable foreign key constraints
        self.cursor.execute("PRAGMA foreign_keys = ON")
        self.connection.commit()
    
    def create_tables(self):
        """Create all necessary tables if they don't exist."""
        # Students table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        
        # Instructors table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS instructors (
                instructor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                department TEXT NOT NULL
            )
        """)
        
        # Courses table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT NOT NULL,
                course_code TEXT UNIQUE NOT NULL,
                instructor_id INTEGER,
                FOREIGN KEY (instructor_id) REFERENCES instructors(instructor_id)
            )
        """)
        
        # Registrations table (many-to-many relationship)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS registrations (
                registration_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                course_id INTEGER NOT NULL,
                enrollment_date TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students(student_id),
                FOREIGN KEY (course_id) REFERENCES courses(course_id),
                UNIQUE(student_id, course_id)
            )
        """)
        
        self.connection.commit()
    
    # Student operations
    def add_student(self, name, age, email):
        """Add a new student to the database."""
        try:
            self.cursor.execute(
                "INSERT INTO students (name, age, email) VALUES (?, ?, ?)",
                (name, age, email)
            )
            self.connection.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError as e:
            return None
    
    def get_all_students(self):
        """Retrieve all students from the database."""
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
    
    def get_student_by_id(self, student_id):
        """Get a specific student by ID."""
        self.cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
        return self.cursor.fetchone()
    
    def update_student(self, student_id, name, age, email):
        """Update student information."""
        try:
            self.cursor.execute(
                "UPDATE students SET name = ?, age = ?, email = ? WHERE student_id = ?",
                (name, age, email, student_id)
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def delete_student(self, student_id):
        """Delete a student from the database."""
        try:
            self.cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
            self.connection.commit()
            return True
        except Exception:
            return False
    
    # Instructor operations
    def add_instructor(self, name, email, department):
        """Add a new instructor to the database."""
        try:
            self.cursor.execute(
                "INSERT INTO instructors (name, email, department) VALUES (?, ?, ?)",
                (name, email, department)
            )
            self.connection.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    def get_all_instructors(self):
        """Retrieve all instructors from the database."""
        self.cursor.execute("SELECT * FROM instructors")
        return self.cursor.fetchall()
    
    def get_instructor_by_id(self, instructor_id):
        """Get a specific instructor by ID."""
        self.cursor.execute("SELECT * FROM instructors WHERE instructor_id = ?", (instructor_id,))
        return self.cursor.fetchone()
    
    def update_instructor(self, instructor_id, name, email, department):
        """Update instructor information."""
        try:
            self.cursor.execute(
                "UPDATE instructors SET name = ?, email = ?, department = ? WHERE instructor_id = ?",
                (name, email, department, instructor_id)
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def delete_instructor(self, instructor_id):
        """Delete an instructor from the database."""
        try:
            self.cursor.execute("DELETE FROM instructors WHERE instructor_id = ?", (instructor_id,))
            self.connection.commit()
            return True
        except Exception:
            return False
    
    # Course operations
    def add_course(self, course_name, course_code, instructor_id):
        """Add a new course to the database."""
        try:
            self.cursor.execute(
                "INSERT INTO courses (course_name, course_code, instructor_id) VALUES (?, ?, ?)",
                (course_name, course_code, instructor_id)
            )
            self.connection.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    def get_all_courses(self):
        """Retrieve all courses from the database."""
        self.cursor.execute("""
            SELECT c.course_id, c.course_name, c.course_code, 
                   i.name as instructor_name, c.instructor_id
            FROM courses c
            LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
        """)
        return self.cursor.fetchall()
    
    def get_course_by_id(self, course_id):
        """Get a specific course by ID."""
        self.cursor.execute("""
            SELECT c.course_id, c.course_name, c.course_code, 
                   i.name as instructor_name, c.instructor_id
            FROM courses c
            LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
            WHERE c.course_id = ?
        """, (course_id,))
        return self.cursor.fetchone()
    
    def update_course(self, course_id, course_name, course_code, instructor_id):
        """Update course information."""
        try:
            self.cursor.execute(
                "UPDATE courses SET course_name = ?, course_code = ?, instructor_id = ? WHERE course_id = ?",
                (course_name, course_code, instructor_id, course_id)
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def delete_course(self, course_id):
        """Delete a course from the database."""
        try:
            self.cursor.execute("DELETE FROM courses WHERE course_id = ?", (course_id,))
            self.connection.commit()
            return True
        except Exception:
            return False
    
    # Registration operations
    def register_student_for_course(self, student_id, course_id, enrollment_date):
        """Register a student for a course."""
        try:
            self.cursor.execute(
                "INSERT INTO registrations (student_id, course_id, enrollment_date) VALUES (?, ?, ?)",
                (student_id, course_id, enrollment_date)
            )
            self.connection.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    def get_student_registrations(self, student_id):
        """Get all courses a student is registered for."""
        self.cursor.execute("""
            SELECT r.registration_id, c.course_id, c.course_name, c.course_code,
                   i.name as instructor_name, r.enrollment_date
            FROM registrations r
            JOIN courses c ON r.course_id = c.course_id
            LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
            WHERE r.student_id = ?
        """, (student_id,))
        return self.cursor.fetchall()
    
    def get_course_registrations(self, course_id):
        """Get all students registered for a course."""
        self.cursor.execute("""
            SELECT r.registration_id, s.student_id, s.name, s.email, r.enrollment_date
            FROM registrations r
            JOIN students s ON r.student_id = s.student_id
            WHERE r.course_id = ?
        """, (course_id,))
        return self.cursor.fetchall()
    
    def get_all_registrations(self):
        """Get all registrations."""
        self.cursor.execute("""
            SELECT r.registration_id, s.name as student_name, c.course_name,
                   i.name as instructor_name, r.enrollment_date
            FROM registrations r
            JOIN students s ON r.student_id = s.student_id
            JOIN courses c ON r.course_id = c.course_id
            LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
        """)
        return self.cursor.fetchall()
    
    def delete_registration(self, registration_id):
        """Delete a registration."""
        try:
            self.cursor.execute("DELETE FROM registrations WHERE registration_id = ?", (registration_id,))
            self.connection.commit()
            return True
        except Exception:
            return False
    
    def close(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()
