"""
Demo script showing the student management system in action.
This runs without GUI to demonstrate the system's capabilities.
"""

from database import Database
from models import Student, Instructor, Course, Registration
from datetime import datetime
import os


def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60)


def demo_student_management():
    """Demonstrate student management functionality."""
    print_header("STUDENT MANAGEMENT DEMO")
    
    # Remove demo database if exists
    demo_db = "demo_school.db"
    if os.path.exists(demo_db):
        os.remove(demo_db)
    
    # Initialize database
    print("\n1. Initializing Database...")
    db = Database(demo_db)
    print("✓ Database created successfully")
    
    # Add students
    print("\n2. Adding Students...")
    students_data = [
        ("Alice Johnson", 20, "alice@university.edu"),
        ("Bob Smith", 22, "bob@university.edu"),
        ("Charlie Brown", 21, "charlie@university.edu"),
    ]
    
    student_ids = []
    for name, age, email in students_data:
        student_id = db.add_student(name, age, email)
        student_ids.append(student_id)
        print(f"  ✓ Added: {name} (ID: {student_id})")
    
    # Display all students
    print("\n3. Displaying All Students...")
    students = db.get_all_students()
    print(f"  Total students: {len(students)}")
    for student in students:
        s = Student(*student)
        print(f"  - {s}")
    
    # Add instructors
    print("\n4. Adding Instructors...")
    instructors_data = [
        ("Dr. John Smith", "dr.smith@university.edu", "Computer Science"),
        ("Prof. Sarah Johnson", "prof.johnson@university.edu", "Mathematics"),
    ]
    
    instructor_ids = []
    for name, email, dept in instructors_data:
        instructor_id = db.add_instructor(name, email, dept)
        instructor_ids.append(instructor_id)
        print(f"  ✓ Added: {name} (ID: {instructor_id})")
    
    # Display all instructors
    print("\n5. Displaying All Instructors...")
    instructors = db.get_all_instructors()
    print(f"  Total instructors: {len(instructors)}")
    for instructor in instructors:
        i = Instructor(*instructor)
        print(f"  - {i}")
    
    # Add courses
    print("\n6. Adding Courses...")
    courses_data = [
        ("Introduction to Programming", "CS101", instructor_ids[0]),
        ("Data Structures", "CS201", instructor_ids[0]),
        ("Calculus I", "MATH101", instructor_ids[1]),
    ]
    
    course_ids = []
    for course_name, code, inst_id in courses_data:
        course_id = db.add_course(course_name, code, inst_id)
        course_ids.append(course_id)
        print(f"  ✓ Added: {course_name} ({code}) - ID: {course_id}")
    
    # Display all courses
    print("\n7. Displaying All Courses...")
    courses = db.get_all_courses()
    print(f"  Total courses: {len(courses)}")
    for course in courses:
        c = Course(*course)
        print(f"  - {c}")
    
    # Register students for courses
    print("\n8. Registering Students for Courses...")
    enrollment_date = datetime.now().strftime("%Y-%m-%d")
    
    registrations = [
        (student_ids[0], course_ids[0]),  # Alice -> CS101
        (student_ids[0], course_ids[2]),  # Alice -> MATH101
        (student_ids[1], course_ids[0]),  # Bob -> CS101
        (student_ids[1], course_ids[1]),  # Bob -> CS201
        (student_ids[2], course_ids[1]),  # Charlie -> CS201
    ]
    
    for student_id, course_id in registrations:
        reg_id = db.register_student_for_course(student_id, course_id, enrollment_date)
        student = db.get_student_by_id(student_id)
        course = db.get_course_by_id(course_id)
        print(f"  ✓ Registered: {student[1]} for {course[1]} (Reg ID: {reg_id})")
    
    # Display student registrations
    print("\n9. Displaying Student Registrations...")
    for student_id in student_ids:
        student = db.get_student_by_id(student_id)
        print(f"\n  Student: {student[1]}")
        
        registrations = db.get_student_registrations(student_id)
        if registrations:
            print(f"  Enrolled in {len(registrations)} course(s):")
            for reg in registrations:
                print(f"    - {reg[2]} ({reg[3]}) taught by {reg[4]}")
        else:
            print("  Not enrolled in any courses")
    
    # Display course enrollments
    print("\n10. Displaying Course Enrollments...")
    for course_id in course_ids:
        course = db.get_course_by_id(course_id)
        print(f"\n  Course: {course[1]} ({course[2]})")
        
        students_enrolled = db.get_course_registrations(course_id)
        print(f"  Enrolled students: {len(students_enrolled)}")
        for student in students_enrolled:
            print(f"    - {student[2]} ({student[3]})")
    
    # Display all registrations
    print("\n11. Displaying All Registrations...")
    all_regs = db.get_all_registrations()
    print(f"  Total registrations: {len(all_regs)}")
    for reg in all_regs:
        print(f"  - {reg[1]} enrolled in {reg[2]} (taught by {reg[3]})")
    
    # Test duplicate registration prevention
    print("\n12. Testing Duplicate Registration Prevention...")
    duplicate = db.register_student_for_course(student_ids[0], course_ids[0], enrollment_date)
    if duplicate is None:
        print("  ✓ Duplicate registration correctly prevented")
        print("    (Alice was already registered for CS101)")
    else:
        print("  ✗ Error: Duplicate registration was allowed!")
    
    # Test update operations
    print("\n13. Testing Update Operations...")
    old_student = db.get_student_by_id(student_ids[0])
    print(f"  Before: {old_student[1]}, Age: {old_student[2]}")
    
    success = db.update_student(student_ids[0], "Alice Updated", 21, old_student[3])
    if success:
        new_student = db.get_student_by_id(student_ids[0])
        print(f"  After:  {new_student[1]}, Age: {new_student[2]}")
        print("  ✓ Student updated successfully")
    
    # Summary
    print_header("SUMMARY")
    print(f"  Students:      {len(db.get_all_students())}")
    print(f"  Instructors:   {len(db.get_all_instructors())}")
    print(f"  Courses:       {len(db.get_all_courses())}")
    print(f"  Registrations: {len(db.get_all_registrations())}")
    
    # Close database
    print("\n14. Closing Database...")
    db.close()
    print("✓ Database closed")
    
    # Clean up
    print("\n15. Cleaning up...")
    os.remove(demo_db)
    print("✓ Demo database removed")
    
    print_header("DEMO COMPLETED SUCCESSFULLY")
    print("\nThis demonstrates the core functionality of the system.")
    print("The same operations are available through the GUI interfaces:")
    print("  - Tkinter GUI: Manages students, instructors, and courses")
    print("  - PyQt5 GUI: Handles course registration")
    print("\nTo use the GUI applications:")
    print("  python main.py")


if __name__ == "__main__":
    demo_student_management()
