import sqlite3
import os
import shutil
from typing import List, Dict, Any, Optional

class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None
        
    def connect(self):
        """Establish a connection to the database."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row  # Access columns by name
        
    def close(self):
        """Close the database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None
            
    def __enter__(self):
        self.connect()
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
        
    def create_tables(self):
        """Create all necessary tables for the school management system."""
        with self:
            cursor = self.conn.cursor()
            
            # Create students table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    student_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    email TEXT NOT NULL
                )
            ''')
            
            # Create instructors table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS instructors (
                    instructor_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    email TEXT NOT NULL
                )
            ''')
            
            # Create courses table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS courses (
                    course_id TEXT PRIMARY KEY,
                    course_name TEXT NOT NULL,
                    instructor_id TEXT,
                    FOREIGN KEY (instructor_id) REFERENCES instructors(instructor_id)
                )
            ''')
            
            # Create registrations table (join table for student-course relationships)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS registrations (
                    student_id TEXT,
                    course_id TEXT,
                    PRIMARY KEY (student_id, course_id),
                    FOREIGN KEY (student_id) REFERENCES students(student_id),
                    FOREIGN KEY (course_id) REFERENCES courses(course_id)
                )
            ''')
            
            self.conn.commit()
    
    def clear_all(self):
        """Clear all data from the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM registrations")
            cursor.execute("DELETE FROM courses")
            cursor.execute("DELETE FROM instructors")
            cursor.execute("DELETE FROM students")
            self.conn.commit()
    
    # Student operations
    def add_student(self, student_id: str, name: str, age: int, email: str):
        """Add a new student to the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO students (student_id, name, age, email) VALUES (?, ?, ?, ?)",
                (student_id, name, age, email)
            )
            self.conn.commit()
    
    def update_student(self, student_id: str, name: str, age: int, email: str):
        """Update an existing student in the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE students SET name = ?, age = ?, email = ? WHERE student_id = ?",
                (name, age, email, student_id)
            )
            self.conn.commit()
    
    def delete_student(self, student_id: str):
        """Delete a student from the database."""
        with self:
            cursor = self.conn.cursor()
            # First delete any registrations for this student
            cursor.execute("DELETE FROM registrations WHERE student_id = ?", (student_id,))
            # Then delete the student
            cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
            self.conn.commit()
    
    def get_student(self, student_id: str) -> Optional[Dict[str, Any]]:
        """Get a student by ID."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
            row = cursor.fetchone()
            if row:
                return dict(row)
            return None
    
    def list_students(self) -> List[Dict[str, Any]]:
        """List all students with their registered courses."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT s.*, GROUP_CONCAT(r.course_id) as registered_courses
                FROM students s
                LEFT JOIN registrations r ON s.student_id = r.student_id
                GROUP BY s.student_id
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    # Instructor operations
    def add_instructor(self, instructor_id: str, name: str, age: int, email: str):
        """Add a new instructor to the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO instructors (instructor_id, name, age, email) VALUES (?, ?, ?, ?)",
                (instructor_id, name, age, email)
            )
            self.conn.commit()
    
    def update_instructor(self, instructor_id: str, name: str, age: int, email: str):
        """Update an existing instructor in the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE instructors SET name = ?, age = ?, email = ? WHERE instructor_id = ?",
                (name, age, email, instructor_id)
            )
            self.conn.commit()
    
    def delete_instructor(self, instructor_id: str):
        """Delete an instructor from the database."""
        with self:
            cursor = self.conn.cursor()
            # First update any courses taught by this instructor
            cursor.execute("UPDATE courses SET instructor_id = NULL WHERE instructor_id = ?", (instructor_id,))
            # Then delete the instructor
            cursor.execute("DELETE FROM instructors WHERE instructor_id = ?", (instructor_id,))
            self.conn.commit()
    
    def get_instructor(self, instructor_id: str) -> Optional[Dict[str, Any]]:
        """Get an instructor by ID."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM instructors WHERE instructor_id = ?", (instructor_id,))
            row = cursor.fetchone()
            if row:
                return dict(row)
            return None
    
    def list_instructors(self) -> List[Dict[str, Any]]:
        """List all instructors with their assigned courses."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT i.*, GROUP_CONCAT(c.course_id) as assigned_courses
                FROM instructors i
                LEFT JOIN courses c ON i.instructor_id = c.instructor_id
                GROUP BY i.instructor_id
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    # Course operations
    def add_course(self, course_id: str, course_name: str, instructor_id: Optional[str] = None):
        """Add a new course to the database."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO courses (course_id, course_name, instructor_id) VALUES (?, ?, ?)",
                (course_id, course_name, instructor_id)
            )
            self.conn.commit()
    
    def update_course(self, course_id: str, course_name: Optional[str] = None, instructor_id: Optional[str] = None):
        """Update an existing course in the database."""
        with self:
            cursor = self.conn.cursor()
            if course_name and instructor_id is not None:
                cursor.execute(
                    "UPDATE courses SET course_name = ?, instructor_id = ? WHERE course_id = ?",
                    (course_name, instructor_id, course_id)
                )
            elif course_name:
                cursor.execute(
                    "UPDATE courses SET course_name = ? WHERE course_id = ?",
                    (course_name, course_id)
                )
            elif instructor_id is not None:
                cursor.execute(
                    "UPDATE courses SET instructor_id = ? WHERE course_id = ?",
                    (instructor_id, course_id)
                )
            self.conn.commit()
    
    def delete_course(self, course_id: str):
        """Delete a course from the database."""
        with self:
            cursor = self.conn.cursor()
            # First delete any registrations for this course
            cursor.execute("DELETE FROM registrations WHERE course_id = ?", (course_id,))
            # Then delete the course
            cursor.execute("DELETE FROM courses WHERE course_id = ?", (course_id,))
            self.conn.commit()
    
    def get_course(self, course_id: str) -> Optional[Dict[str, Any]]:
        """Get a course by ID."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM courses WHERE course_id = ?", (course_id,))
            row = cursor.fetchone()
            if row:
                return dict(row)
            return None
    
    def list_courses(self) -> List[Dict[str, Any]]:
        """List all courses with instructor and enrolled students."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT c.*, i.name as instructor_name, i.email as instructor_email,
                       GROUP_CONCAT(r.student_id) as enrolled_student_ids
                FROM courses c
                LEFT JOIN instructors i ON c.instructor_id = i.instructor_id
                LEFT JOIN registrations r ON c.course_id = r.course_id
                GROUP BY c.course_id
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    # Registration operations
    def register_student(self, student_id: str, course_id: str):
        """Register a student for a course."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT OR IGNORE INTO registrations (student_id, course_id) VALUES (?, ?)",
                (student_id, course_id)
            )
            self.conn.commit()
    
    def unregister_student(self, student_id: str, course_id: str):
        """Unregister a student from a course."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "DELETE FROM registrations WHERE student_id = ? AND course_id = ?",
                (student_id, course_id)
            )
            self.conn.commit()
    
    def assign_instructor(self, course_id: str, instructor_id: str):
        """Assign an instructor to a course."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE courses SET instructor_id = ? WHERE course_id = ?",
                (instructor_id, course_id)
            )
            self.conn.commit()
    
    def unassign_instructor(self, course_id: str):
        """Unassign an instructor from a course."""
        with self:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE courses SET instructor_id = NULL WHERE course_id = ?",
                (course_id,)
            )
            self.conn.commit()
    
    # Backup and restore
    def backup(self, backup_path: str):
        """Create a backup of the database."""
        if self.conn:
            self.close()
        shutil.copy2(self.db_path, backup_path)
        self.connect()