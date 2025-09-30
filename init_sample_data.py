"""
Initialize the database with sample data.
This script creates sample students, instructors, courses, and registrations.
"""

from database import Database
from datetime import datetime, timedelta
import os


def initialize_sample_data():
    """Initialize database with sample data."""
    print("=" * 60)
    print("Initializing Database with Sample Data")
    print("=" * 60)
    
    # Check if database already exists
    db_path = os.path.join(os.path.dirname(__file__), "school.db")
    if os.path.exists(db_path):
        response = input("\nDatabase already exists. Do you want to reset it? (yes/no): ")
        if response.lower() not in ['yes', 'y']:
            print("Initialization cancelled.")
            return
        os.remove(db_path)
        print("Existing database removed.")
    
    # Initialize database
    print("\nInitializing database...")
    db = Database()
    print("✓ Database initialized")
    
    # Add sample students
    print("\nAdding sample students...")
    students_data = [
        ("Alice Johnson", 20, "alice.johnson@example.com"),
        ("Bob Smith", 22, "bob.smith@example.com"),
        ("Charlie Brown", 21, "charlie.brown@example.com"),
        ("Diana Prince", 23, "diana.prince@example.com"),
        ("Ethan Hunt", 20, "ethan.hunt@example.com"),
        ("Fiona Green", 22, "fiona.green@example.com"),
    ]
    
    student_ids = []
    for name, age, email in students_data:
        student_id = db.add_student(name, age, email)
        student_ids.append(student_id)
        print(f"  ✓ Added student: {name}")
    
    # Add sample instructors
    print("\nAdding sample instructors...")
    instructors_data = [
        ("Dr. John Smith", "john.smith@university.edu", "Computer Science"),
        ("Prof. Sarah Johnson", "sarah.johnson@university.edu", "Mathematics"),
        ("Dr. Michael Brown", "michael.brown@university.edu", "Physics"),
        ("Prof. Emily Davis", "emily.davis@university.edu", "Computer Science"),
    ]
    
    instructor_ids = []
    for name, email, department in instructors_data:
        instructor_id = db.add_instructor(name, email, department)
        instructor_ids.append(instructor_id)
        print(f"  ✓ Added instructor: {name}")
    
    # Add sample courses
    print("\nAdding sample courses...")
    courses_data = [
        ("Introduction to Programming", "CS101", instructor_ids[0]),
        ("Data Structures and Algorithms", "CS201", instructor_ids[0]),
        ("Database Systems", "CS301", instructor_ids[3]),
        ("Calculus I", "MATH101", instructor_ids[1]),
        ("Linear Algebra", "MATH201", instructor_ids[1]),
        ("Physics I", "PHYS101", instructor_ids[2]),
        ("Web Development", "CS250", instructor_ids[3]),
    ]
    
    course_ids = []
    for course_name, course_code, instructor_id in courses_data:
        course_id = db.add_course(course_name, course_code, instructor_id)
        course_ids.append(course_id)
        print(f"  ✓ Added course: {course_name} ({course_code})")
    
    # Add sample registrations
    print("\nAdding sample registrations...")
    base_date = datetime.now()
    registrations_data = [
        (student_ids[0], course_ids[0], base_date - timedelta(days=30)),  # Alice -> CS101
        (student_ids[0], course_ids[3], base_date - timedelta(days=30)),  # Alice -> MATH101
        (student_ids[1], course_ids[0], base_date - timedelta(days=28)),  # Bob -> CS101
        (student_ids[1], course_ids[1], base_date - timedelta(days=28)),  # Bob -> CS201
        (student_ids[2], course_ids[1], base_date - timedelta(days=25)),  # Charlie -> CS201
        (student_ids[2], course_ids[3], base_date - timedelta(days=25)),  # Charlie -> MATH101
        (student_ids[3], course_ids[2], base_date - timedelta(days=20)),  # Diana -> CS301
        (student_ids[3], course_ids[4], base_date - timedelta(days=20)),  # Diana -> MATH201
        (student_ids[4], course_ids[0], base_date - timedelta(days=15)),  # Ethan -> CS101
        (student_ids[4], course_ids[5], base_date - timedelta(days=15)),  # Ethan -> PHYS101
        (student_ids[5], course_ids[6], base_date - timedelta(days=10)),  # Fiona -> CS250
        (student_ids[5], course_ids[3], base_date - timedelta(days=10)),  # Fiona -> MATH101
    ]
    
    for student_id, course_id, enrollment_date in registrations_data:
        date_str = enrollment_date.strftime("%Y-%m-%d")
        reg_id = db.register_student_for_course(student_id, course_id, date_str)
        student = db.get_student_by_id(student_id)
        course = db.get_course_by_id(course_id)
        print(f"  ✓ Registered {student[1]} for {course[1]}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("Sample Data Summary")
    print("=" * 60)
    print(f"Students: {len(student_ids)}")
    print(f"Instructors: {len(instructor_ids)}")
    print(f"Courses: {len(course_ids)}")
    print(f"Registrations: {len(registrations_data)}")
    print("\n✓ Database initialized successfully with sample data!")
    print("\nYou can now run the application:")
    print("  python main.py")
    print("=" * 60)
    
    db.close()


if __name__ == "__main__":
    initialize_sample_data()
