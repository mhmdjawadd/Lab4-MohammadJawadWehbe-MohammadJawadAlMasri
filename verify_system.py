"""
Verification script for the student management system.
Tests all functionality without requiring GUI libraries.
"""

import os
import sys
from datetime import datetime


def verify_imports():
    """Verify all modules can be imported."""
    print("=" * 60)
    print("1. Verifying module imports...")
    print("=" * 60)
    
    try:
        import database
        print("✓ database module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import database: {e}")
        return False
    
    try:
        import models
        print("✓ models module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import models: {e}")
        return False
    
    try:
        # Check syntax without requiring tkinter
        with open('tkinter_gui.py', 'r') as f:
            compile(f.read(), 'tkinter_gui.py', 'exec')
        print("✓ tkinter_gui.py syntax is valid")
    except SyntaxError as e:
        print(f"✗ Syntax error in tkinter_gui.py: {e}")
        return False
    
    try:
        # Check syntax without requiring PyQt5
        with open('pyqt5_gui.py', 'r') as f:
            compile(f.read(), 'pyqt5_gui.py', 'exec')
        print("✓ pyqt5_gui.py syntax is valid")
    except SyntaxError as e:
        print(f"✗ Syntax error in pyqt5_gui.py: {e}")
        return False
    
    try:
        with open('main.py', 'r') as f:
            compile(f.read(), 'main.py', 'exec')
        print("✓ main.py syntax is valid")
    except SyntaxError as e:
        print(f"✗ Syntax error in main.py: {e}")
        return False
    
    return True


def verify_database_functionality():
    """Verify database operations work correctly."""
    print("\n" + "=" * 60)
    print("2. Verifying database functionality...")
    print("=" * 60)
    
    from database import Database
    
    # Remove test database if it exists
    test_db = "verify_test.db"
    if os.path.exists(test_db):
        os.remove(test_db)
    
    try:
        # Create database
        db = Database(test_db)
        print("✓ Database created successfully")
        
        # Test student operations
        student_id = db.add_student("Test Student", 20, "test@example.com")
        assert student_id is not None, "Failed to add student"
        print("✓ Student addition works")
        
        students = db.get_all_students()
        assert len(students) == 1, "Failed to retrieve students"
        print("✓ Student retrieval works")
        
        # Test instructor operations
        instructor_id = db.add_instructor("Test Instructor", "instructor@example.com", "CS")
        assert instructor_id is not None, "Failed to add instructor"
        print("✓ Instructor addition works")
        
        # Test course operations
        course_id = db.add_course("Test Course", "TEST101", instructor_id)
        assert course_id is not None, "Failed to add course"
        print("✓ Course addition works")
        
        # Test registration
        date_str = datetime.now().strftime("%Y-%m-%d")
        reg_id = db.register_student_for_course(student_id, course_id, date_str)
        assert reg_id is not None, "Failed to register student"
        print("✓ Student registration works")
        
        # Test duplicate prevention
        duplicate_reg = db.register_student_for_course(student_id, course_id, date_str)
        assert duplicate_reg is None, "Duplicate registration was not prevented"
        print("✓ Duplicate registration prevention works")
        
        # Test queries
        student_courses = db.get_student_registrations(student_id)
        assert len(student_courses) == 1, "Failed to get student registrations"
        print("✓ Student registrations query works")
        
        course_students = db.get_course_registrations(course_id)
        assert len(course_students) == 1, "Failed to get course registrations"
        print("✓ Course registrations query works")
        
        # Test update operations
        success = db.update_student(student_id, "Updated Student", 21, "updated@example.com")
        assert success, "Failed to update student"
        print("✓ Student update works")
        
        # Test delete operations
        success = db.delete_registration(reg_id)
        assert success, "Failed to delete registration"
        print("✓ Registration deletion works")
        
        db.close()
        print("✓ Database closed successfully")
        
        # Clean up
        os.remove(test_db)
        
        return True
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        if os.path.exists(test_db):
            os.remove(test_db)
        return False


def verify_models():
    """Verify data models work correctly."""
    print("\n" + "=" * 60)
    print("3. Verifying data models...")
    print("=" * 60)
    
    try:
        from models import Student, Instructor, Course, Registration
        
        # Test Student model
        student = Student(1, "John Doe", 20, "john@example.com")
        assert student.student_id == 1
        assert student.name == "John Doe"
        student_dict = student.to_dict()
        assert student_dict['student_id'] == 1
        print("✓ Student model works")
        
        # Test Instructor model
        instructor = Instructor(1, "Dr. Smith", "smith@example.com", "CS")
        assert instructor.instructor_id == 1
        assert instructor.department == "CS"
        instructor_dict = instructor.to_dict()
        assert instructor_dict['instructor_id'] == 1
        print("✓ Instructor model works")
        
        # Test Course model
        course = Course(1, "Test Course", "TEST101", 1, "Dr. Smith")
        assert course.course_id == 1
        assert course.course_code == "TEST101"
        course_dict = course.to_dict()
        assert course_dict['course_id'] == 1
        print("✓ Course model works")
        
        # Test Registration model
        reg = Registration(1, 1, 1, "2024-01-01", "John Doe", "Test Course", "Dr. Smith")
        assert reg.registration_id == 1
        assert reg.student_name == "John Doe"
        reg_dict = reg.to_dict()
        assert reg_dict['registration_id'] == 1
        print("✓ Registration model works")
        
        return True
    except Exception as e:
        print(f"✗ Models test failed: {e}")
        return False


def verify_file_structure():
    """Verify all required files are present."""
    print("\n" + "=" * 60)
    print("4. Verifying file structure...")
    print("=" * 60)
    
    required_files = [
        'database.py',
        'models.py',
        'tkinter_gui.py',
        'pyqt5_gui.py',
        'main.py',
        'init_sample_data.py',
        'test_database.py',
        'requirements.txt',
        'README.md',
        '.gitignore'
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} is missing")
            all_present = False
    
    return all_present


def verify_documentation():
    """Verify documentation is complete."""
    print("\n" + "=" * 60)
    print("5. Verifying documentation...")
    print("=" * 60)
    
    try:
        with open('README.md', 'r') as f:
            readme = f.read()
        
        required_sections = [
            'Overview',
            'Features',
            'Requirements',
            'Installation',
            'Usage',
            'Database Structure',
            'Project Structure',
            'GUI Features'
        ]
        
        all_present = True
        for section in required_sections:
            if section in readme:
                print(f"✓ README contains '{section}' section")
            else:
                print(f"✗ README missing '{section}' section")
                all_present = False
        
        return all_present
    except Exception as e:
        print(f"✗ Documentation verification failed: {e}")
        return False


def main():
    """Run all verification tests."""
    print("\n" + "=" * 70)
    print(" " * 10 + "STUDENT MANAGEMENT SYSTEM VERIFICATION")
    print("=" * 70)
    
    results = []
    
    # Run all verification tests
    results.append(("Module Imports", verify_imports()))
    results.append(("Database Functionality", verify_database_functionality()))
    results.append(("Data Models", verify_models()))
    results.append(("File Structure", verify_file_structure()))
    results.append(("Documentation", verify_documentation()))
    
    # Print summary
    print("\n" + "=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    
    all_passed = True
    for test_name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 70)
    
    if all_passed:
        print("\n✓ All verifications passed successfully!")
        print("\nThe system is ready to use. To run the application:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. (Optional) Initialize sample data: python init_sample_data.py")
        print("  3. Run the application: python main.py")
        print("\nNote: GUI applications require a display environment with")
        print("      tkinter and PyQt5 installed.")
        return 0
    else:
        print("\n✗ Some verifications failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
