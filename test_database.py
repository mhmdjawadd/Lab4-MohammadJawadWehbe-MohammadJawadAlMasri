"""
Test script for the student management system database operations.
"""

from database import Database
from datetime import datetime
import os


def test_database_operations():
    """Test all database operations."""
    print("=" * 60)
    print("Testing Student Management System Database")
    print("=" * 60)
    
    # Remove existing test database if it exists
    test_db = "test_school.db"
    if os.path.exists(test_db):
        os.remove(test_db)
    
    # Initialize database
    print("\n1. Initializing database...")
    db = Database(test_db)
    print("✓ Database initialized successfully")
    
    # Test student operations
    print("\n2. Testing student operations...")
    student_id1 = db.add_student("John Doe", 20, "john.doe@example.com")
    student_id2 = db.add_student("Jane Smith", 22, "jane.smith@example.com")
    print(f"✓ Added student 1 with ID: {student_id1}")
    print(f"✓ Added student 2 with ID: {student_id2}")
    
    students = db.get_all_students()
    print(f"✓ Retrieved {len(students)} students")
    for student in students:
        print(f"  - {student}")
    
    # Test instructor operations
    print("\n3. Testing instructor operations...")
    instructor_id1 = db.add_instructor("Dr. Smith", "dr.smith@example.com", "Computer Science")
    instructor_id2 = db.add_instructor("Prof. Johnson", "prof.johnson@example.com", "Mathematics")
    print(f"✓ Added instructor 1 with ID: {instructor_id1}")
    print(f"✓ Added instructor 2 with ID: {instructor_id2}")
    
    instructors = db.get_all_instructors()
    print(f"✓ Retrieved {len(instructors)} instructors")
    for instructor in instructors:
        print(f"  - {instructor}")
    
    # Test course operations
    print("\n4. Testing course operations...")
    course_id1 = db.add_course("Introduction to Programming", "CS101", instructor_id1)
    course_id2 = db.add_course("Calculus I", "MATH101", instructor_id2)
    course_id3 = db.add_course("Data Structures", "CS201", instructor_id1)
    print(f"✓ Added course 1 with ID: {course_id1}")
    print(f"✓ Added course 2 with ID: {course_id2}")
    print(f"✓ Added course 3 with ID: {course_id3}")
    
    courses = db.get_all_courses()
    print(f"✓ Retrieved {len(courses)} courses")
    for course in courses:
        print(f"  - {course}")
    
    # Test registration operations
    print("\n5. Testing registration operations...")
    enrollment_date = datetime.now().strftime("%Y-%m-%d")
    reg_id1 = db.register_student_for_course(student_id1, course_id1, enrollment_date)
    reg_id2 = db.register_student_for_course(student_id1, course_id2, enrollment_date)
    reg_id3 = db.register_student_for_course(student_id2, course_id1, enrollment_date)
    print(f"✓ Registered student 1 for course 1 (Reg ID: {reg_id1})")
    print(f"✓ Registered student 1 for course 2 (Reg ID: {reg_id2})")
    print(f"✓ Registered student 2 for course 1 (Reg ID: {reg_id3})")
    
    # Test duplicate registration (should fail)
    print("\n6. Testing duplicate registration prevention...")
    duplicate_reg = db.register_student_for_course(student_id1, course_id1, enrollment_date)
    if duplicate_reg is None:
        print("✓ Duplicate registration correctly prevented")
    else:
        print("✗ ERROR: Duplicate registration was allowed!")
    
    # Test student registrations query
    print("\n7. Testing student registrations query...")
    student1_courses = db.get_student_registrations(student_id1)
    print(f"✓ Student 1 is registered for {len(student1_courses)} courses:")
    for reg in student1_courses:
        print(f"  - {reg}")
    
    # Test course registrations query
    print("\n8. Testing course registrations query...")
    course1_students = db.get_course_registrations(course_id1)
    print(f"✓ Course 1 has {len(course1_students)} students registered:")
    for reg in course1_students:
        print(f"  - {reg}")
    
    # Test all registrations query
    print("\n9. Testing all registrations query...")
    all_registrations = db.get_all_registrations()
    print(f"✓ Retrieved {len(all_registrations)} total registrations:")
    for reg in all_registrations:
        print(f"  - {reg}")
    
    # Test update operations
    print("\n10. Testing update operations...")
    success = db.update_student(student_id1, "John Updated", 21, "john.updated@example.com")
    if success:
        print("✓ Student updated successfully")
        updated_student = db.get_student_by_id(student_id1)
        print(f"  - {updated_student}")
    else:
        print("✗ Failed to update student")
    
    # Test delete operations
    print("\n11. Testing delete operations...")
    success = db.delete_registration(reg_id1)
    if success:
        print("✓ Registration deleted successfully")
    else:
        print("✗ Failed to delete registration")
    
    # Verify deletion
    remaining_regs = db.get_all_registrations()
    print(f"✓ Remaining registrations: {len(remaining_regs)}")
    
    # Close database
    print("\n12. Closing database...")
    db.close()
    print("✓ Database closed successfully")
    
    print("\n" + "=" * 60)
    print("All tests completed successfully!")
    print("=" * 60)
    
    # Clean up test database
    if os.path.exists(test_db):
        os.remove(test_db)
        print(f"\n✓ Test database '{test_db}' removed")


if __name__ == "__main__":
    test_database_operations()
