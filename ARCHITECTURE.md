# System Architecture

## Overview
The Student Management System is a comprehensive application that manages students, instructors, courses, and course registrations with dual GUI interfaces.

## Architecture Layers

```
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
├───────────────────────────┬─────────────────────────────────┤
│     Tkinter GUI           │        PyQt5 GUI                │
│  (tkinter_gui.py)         │     (pyqt5_gui.py)              │
│                           │                                  │
│  - Student Management     │  - Course Registration          │
│  - Instructor Management  │  - View Registrations           │
│  - Course Management      │  - Manage Enrollments           │
└───────────────────────────┴─────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                    │
│                        (models.py)                           │
│                                                              │
│  - Student Model                                            │
│  - Instructor Model                                         │
│  - Course Model                                             │
│  - Registration Model                                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATA ACCESS LAYER                       │
│                       (database.py)                          │
│                                                              │
│  - Database Connection Management                           │
│  - CRUD Operations for Students                             │
│  - CRUD Operations for Instructors                          │
│  - CRUD Operations for Courses                              │
│  - Registration Management                                   │
│  - Query Operations                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      PERSISTENCE LAYER                       │
│                      (school.db - SQLite)                    │
│                                                              │
│  Tables:                                                     │
│  - students                                                  │
│  - instructors                                               │
│  - courses                                                   │
│  - registrations                                             │
└─────────────────────────────────────────────────────────────┘
```

## Database Schema

```
┌─────────────────────┐         ┌──────────────────────┐
│     students        │         │    instructors       │
├─────────────────────┤         ├──────────────────────┤
│ student_id (PK)     │         │ instructor_id (PK)   │
│ name                │         │ name                 │
│ age                 │         │ email (UNIQUE)       │
│ email (UNIQUE)      │         │ department           │
└─────────────────────┘         └──────────────────────┘
           │                              │
           │                              │
           │    ┌──────────────────┐     │
           │    │    courses       │     │
           │    ├──────────────────┤     │
           │    │ course_id (PK)   │     │
           │    │ course_name      │     │
           │    │ course_code      │◄────┘
           │    │ instructor_id(FK)│
           │    └──────────────────┘
           │              │
           │              │
           │    ┌──────────────────┐
           │    │  registrations   │
           │    ├──────────────────┤
           └───►│ registration_id  │
                │ student_id (FK)  │
                │ course_id (FK)   │◄────┘
                │ enrollment_date  │
                └──────────────────┘
```

## Data Flow

### Adding a Student (Tkinter GUI)
```
User Input → Tkinter Form → Validation → Database.add_student() 
→ SQLite INSERT → Update Treeview → Display Success Message
```

### Registering for a Course (PyQt5 GUI)
```
Select Student → Select Course → Set Date → Click Register
→ Database.register_student_for_course() → SQLite INSERT
→ Refresh Tables → Display Confirmation
```

## Key Features by Component

### database.py
- Connection management with context handling
- CRUD operations for all entities
- Complex queries for registrations
- Foreign key constraint enforcement
- Duplicate prevention
- Transaction management

### models.py
- Student, Instructor, Course, Registration classes
- Data validation
- String representation
- Dictionary conversion for serialization

### tkinter_gui.py
- Tabbed interface for different entities
- Form-based data entry
- Treeview for data display
- CRUD operations with confirmation dialogs
- Real-time data updates

### pyqt5_gui.py
- Modern tabbed interface
- Dropdown selection for students/courses
- Date picker for enrollment dates
- Table display with sorting
- Student-specific course view
- Bulk registration management

## Utility Scripts

### init_sample_data.py
- Creates realistic sample data
- Multiple students, instructors, courses
- Sample registrations
- Database reset capability

### test_database.py
- Unit tests for all database operations
- Validation of constraints
- Error handling tests

### verify_system.py
- Comprehensive system verification
- Module import checks
- Syntax validation
- Functionality tests
- Documentation verification

### demo.py
- Interactive demonstration
- Shows complete workflow
- No GUI required
- Educational tool

## Technology Stack

- **Language**: Python 3.6+
- **Database**: SQLite 3
- **GUI Frameworks**: 
  - Tkinter (built-in)
  - PyQt5 (external dependency)
- **Architecture Pattern**: Layered Architecture
- **Database Pattern**: Repository Pattern

## Design Principles

1. **Separation of Concerns**: Clear separation between GUI, business logic, and data access
2. **DRY (Don't Repeat Yourself)**: Reusable database operations
3. **Single Responsibility**: Each class has one clear purpose
4. **Data Integrity**: Foreign key constraints and unique constraints
5. **User Experience**: Intuitive interfaces with clear feedback
6. **Error Handling**: Graceful error handling with user-friendly messages
7. **Modularity**: Independent components that can be tested separately
