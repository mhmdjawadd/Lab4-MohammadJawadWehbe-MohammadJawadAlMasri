# Lab4-MohammadJawadWehbe-MohammadJawadAlMasri
A Student Management System combining Tkinter and PyQt5 implementations

## Overview
This project is a comprehensive student management system that allows managing students, instructors, and courses with a SQLite database backend. It features two GUI implementations:
- **Tkinter GUI**: For managing students, instructors, and courses
- **PyQt5 GUI**: For course registration and viewing registrations

## Features
- Student management (add, edit, delete, view)
- Instructor management (add, edit, delete, view)
- Course management (add, edit, delete, view)
- Course registration (register students for courses)
- View all registrations
- SQLite database for persistent storage
- Dual GUI interfaces (Tkinter and PyQt5)

## Requirements
- Python 3.6 or higher
- PyQt5 (for PyQt5 GUI)

## Installation
1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Initialize database with sample data:
```bash
python init_sample_data.py
```

## Usage

### Option 1: Launch with Menu
Run the main script to see a menu to choose between GUIs:
```bash
python main.py
```

### Option 2: Launch Specific GUI
Launch Tkinter GUI directly:
```bash
python main.py tkinter
```

Launch PyQt5 GUI directly:
```bash
python main.py pyqt5
```

### Alternative Direct Launch
You can also run the GUI scripts directly:
```bash
python tkinter_gui.py  # For Tkinter GUI
python pyqt5_gui.py    # For PyQt5 GUI
```

## Database Structure
The system uses SQLite with the following tables:
- **students**: student_id, name, age, email
- **instructors**: instructor_id, name, email, department
- **courses**: course_id, course_name, course_code, instructor_id
- **registrations**: registration_id, student_id, course_id, enrollment_date

## Project Structure
```
Lab4-MohammadJawadWehbe-MohammadJawadAlMasri/
├── main.py                # Main entry point with GUI selection menu
├── database.py            # Database connection and operations
├── models.py              # Data models (Student, Instructor, Course, Registration)
├── tkinter_gui.py         # Tkinter GUI for student/instructor/course management
├── pyqt5_gui.py           # PyQt5 GUI for course registration
├── init_sample_data.py    # Script to initialize database with sample data
├── test_database.py       # Database operations test script
├── verify_system.py       # Comprehensive system verification script
├── demo.py                # Interactive demo showing system capabilities
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## Testing and Verification

### Run System Verification
To verify all components are working correctly:
```bash
python verify_system.py
```

### Run Interactive Demo
To see a demonstration of the system's capabilities:
```bash
python demo.py
```

### Run Database Tests
To test database operations:
```bash
python test_database.py
```

## GUI Features

### Tkinter GUI (Student Management)
- **Students Tab**: Add, edit, delete students; view all students
- **Instructors Tab**: Add, edit, delete instructors; view all instructors
- **Courses Tab**: Add, edit, delete courses; assign instructors to courses

### PyQt5 GUI (Course Registration)
- **Register for Course Tab**: Register students for courses with enrollment date
- **View All Registrations Tab**: View all student course registrations
- Unregister students from courses
- View student's current courses

## Notes
- Both GUIs connect to the same SQLite database (school.db)
- Database file is created automatically on first run
- Email addresses must be unique for students and instructors
- Course codes must be unique
- Students cannot register for the same course twice

## Additional Documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - Detailed system architecture and design
