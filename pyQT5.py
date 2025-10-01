import json
import os
import sys
from typing import Dict, List, Any
from models import Student, Instructor, Course
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFormLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QGroupBox,
    QMessageBox,
    QFileDialog,
    QDialog,
)
from db import Database



class EditDialog(QDialog):
    """A dialog window for editing records with dynamic form fields.
    
    This dialog creates a form with input fields based on the provided fields dictionary.
    It includes Save and Cancel buttons for user interaction.
    
    :param title: The title of the dialog window
    :type title: str
    :param fields: Dictionary mapping field labels to their current values
    :type fields: Dict[str, str]
    :param parent: Parent widget for this dialog
    :type parent: QWidget or None
    """
    
    def __init__(self, title: str, fields: Dict[str, str], parent=None):
        """Initialize the edit dialog with specified title and form fields.
        
        Creates input fields for each entry in the fields dictionary and sets up
        the dialog layout with Save and Cancel buttons.
        
        :param title: The title to display in the dialog window
        :type title: str
        :param fields: Dictionary where keys are field labels and values are initial field values
        :type fields: Dict[str, str]
        :param parent: The parent widget, defaults to None
        :type parent: QWidget, optional
        """
        super().__init__(parent)
        self.setWindowTitle(title)
        self.values = {}
        layout = QFormLayout(self)
        self.edits: Dict[str, QLineEdit] = {}
        for label, value in fields.items():
            le = QLineEdit(self)
            le.setText(value)
            layout.addRow(QLabel(label + ":"), le)
            self.edits[label] = le
        btns = QHBoxLayout()
        save_btn = QPushButton("Save", self)
        cancel_btn = QPushButton("Cancel", self)
        save_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        btns.addWidget(save_btn)
        btns.addWidget(cancel_btn)
        layout.addRow(btns)

    def get_values(self) -> Dict[str, str]:
        """Retrieve the current values from all input fields.
        
        Collects the text content from all QLineEdit widgets in the form,
        strips whitespace, and returns as a dictionary.
        
        :returns: Dictionary mapping field labels to their current trimmed values
        :rtype: Dict[str, str]
        """
        return {k: e.text().strip() for k, e in self.edits.items()}


class MainWindow(QMainWindow):
    """Main application window for the School Management System.
    
    This class provides a complete GUI interface for managing students, instructors, 
    and courses. It includes tabs for adding records, managing relationships, and 
    viewing/searching data. The application uses an SQLite database for data persistence.
    
    Features:
    - Add/Edit/Delete students, instructors, and courses
    - Register students to courses
    - Assign instructors to courses  
    - Search and filter records
    - Import/Export data (JSON and CSV formats)
    - Database backup functionality
    
    :ivar db: Database connection and operations handler
    :vartype db: Database
    :ivar tabs: Main tab widget containing all application tabs
    :vartype tabs: QTabWidget
    """
    
    def __init__(self):
        """Initialize the main window and set up the application.
        
        Creates the database connection, initializes the user interface,
        and refreshes all data views to display current information.
        
        :raises Exception: If database connection or table creation fails
        """
        super().__init__()
        self.setWindowTitle("School Management System - PyQt5")

        # Database
        db_path = os.path.join(os.path.dirname(__file__), "school.db")
        self.db = Database(db_path)
        self.db.create_tables()

        self._init_ui()
        self.refresh_all_views()

    # ---------------- UI ----------------
    def _init_ui(self):
        """Initialize the main user interface components.
        
        Creates the main tab widget and sets up three primary tabs:
        - Add Records: For creating new students, instructors, and courses
        - Register / Assign: For managing relationships between entities
        - Records & Search: For viewing, editing, and searching existing data
        """
        self.tabs = QTabWidget(self)
        self.setCentralWidget(self.tabs)

        self.tab_add = QWidget()
        self.tab_rel = QWidget()
        self.tab_records = QWidget()

        self.tabs.addTab(self.tab_add, "Add Records")
        self.tabs.addTab(self.tab_rel, "Register / Assign")
        self.tabs.addTab(self.tab_records, "Records & Search")

        self._build_tab_add()
        self._build_tab_rel()
        self._build_tab_records()

    def _build_tab_add(self):
        """Build the 'Add Records' tab interface.
        
        Creates three grouped forms in a grid layout:
        - Student form: Name, Age, Email, Student ID
        - Instructor form: Name, Age, Email, Instructor ID  
        - Course form: Course Name, Course ID, Instructor selection
        
        Each form includes validation and database insertion functionality.
        """
        layout = QGridLayout(self.tab_add)

        # Student form
        student_group = QGroupBox("Add Student", self.tab_add)
        sf = QFormLayout(student_group)
        self.s_name = QLineEdit()
        self.s_age = QLineEdit()
        self.s_email = QLineEdit()
        self.s_id = QLineEdit()
        sf.addRow("Name:", self.s_name)
        sf.addRow("Age:", self.s_age)
        sf.addRow("Email:", self.s_email)
        sf.addRow("Student ID:", self.s_id)
        add_student_btn = QPushButton("Add Student")
        add_student_btn.clicked.connect(self.on_add_student)
        sf.addRow(add_student_btn)

        # Instructor form
        instructor_group = QGroupBox("Add Instructor", self.tab_add)
        inf = QFormLayout(instructor_group)
        self.i_name = QLineEdit()
        self.i_age = QLineEdit()
        self.i_email = QLineEdit()
        self.i_id = QLineEdit()
        inf.addRow("Name:", self.i_name)
        inf.addRow("Age:", self.i_age)
        inf.addRow("Email:", self.i_email)
        inf.addRow("Instructor ID:", self.i_id)
        add_instructor_btn = QPushButton("Add Instructor")
        add_instructor_btn.clicked.connect(self.on_add_instructor)
        inf.addRow(add_instructor_btn)

        # Course form
        course_group = QGroupBox("Add Course", self.tab_add)
        cf = QFormLayout(course_group)
        self.c_name = QLineEdit()
        self.c_id = QLineEdit()
        self.c_instructor = QComboBox()
        cf.addRow("Course Name:", self.c_name)
        cf.addRow("Course ID:", self.c_id)
        cf.addRow("Instructor:", self.c_instructor)
        add_course_btn = QPushButton("Add Course")
        add_course_btn.clicked.connect(self.on_add_course)
        cf.addRow(add_course_btn)

        layout.addWidget(student_group, 0, 0)
        layout.addWidget(instructor_group, 0, 1)
        layout.addWidget(course_group, 0, 2)
        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 1)
        layout.setColumnStretch(2, 1)

        self._refresh_instructor_combo()

    def _build_tab_rel(self):
        """Build the 'Register / Assign' tab interface.
        
        Creates two grouped forms for managing entity relationships:
        - Student Registration: Register students to courses
        - Instructor Assignment: Assign instructors to courses
        
        Both forms use combo boxes populated with current database records.
        """
        layout = QGridLayout(self.tab_rel)

        # Register student to course
        reg_group = QGroupBox("Register Student to Course", self.tab_rel)
        rg = QFormLayout(reg_group)
        self.sel_student = QComboBox()
        self.sel_course_for_student = QComboBox()
        reg_btn = QPushButton("Register")
        reg_btn.clicked.connect(self.on_register_student)
        rg.addRow("Student:", self.sel_student)
        rg.addRow("Course:", self.sel_course_for_student)
        rg.addRow(reg_btn)

        # Assign instructor to course
        assign_group = QGroupBox("Assign Instructor to Course", self.tab_rel)
        ag = QFormLayout(assign_group)
        self.sel_course_for_instructor = QComboBox()
        self.c_instructor = QComboBox()
        assign_btn = QPushButton("Assign")
        assign_btn.clicked.connect(self.on_assign_instructor)
        ag.addRow("Course:", self.sel_course_for_instructor)
        ag.addRow("Instructor:", self.c_instructor)
        ag.addRow(assign_btn)

        layout.addWidget(reg_group, 0, 0)
        layout.addWidget(assign_group, 0, 1)
        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 1)

        self._refresh_student_combo()
        self._refresh_course_combos()
        self._refresh_instructor_combo()

    def _build_tab_records(self):
        """Build the 'Records & Search' tab interface.
        
        Creates a comprehensive data management interface including:
        - Search bar with find/clear functionality
        - Three data tables (Students, Instructors, Courses)
        - Edit and Delete buttons for each table
        - Bottom toolbar with Save, Load, Backup, and Export functions
        
        Tables support selection and real-time search filtering.
        """
        root_layout = QVBoxLayout(self.tab_records)

        # Search bar
        search_layout = QHBoxLayout()
        search_layout.addWidget(QLabel("Search:"))
        self.search_q = QLineEdit()
        search_layout.addWidget(self.search_q)
        find_btn = QPushButton("Find")
        clear_btn = QPushButton("Clear")
        find_btn.clicked.connect(self.refresh_all_views)
        clear_btn.clicked.connect(self._clear_search)
        search_layout.addWidget(find_btn)
        search_layout.addWidget(clear_btn)
        root_layout.addLayout(search_layout)

        # Tables grid
        grid = QGridLayout()

        # Students table
        self.table_students = QTableWidget(0, 5)
        self.table_students.setHorizontalHeaderLabels(["ID", "Name", "Age", "Email", "Courses"])
        s_actions = QHBoxLayout()
        s_edit = QPushButton("Edit Selected")
        s_del = QPushButton("Delete Selected")
        s_edit.clicked.connect(lambda: self.on_edit("student"))
        s_del.clicked.connect(lambda: self.on_delete("student"))
        s_actions.addWidget(s_edit)
        s_actions.addWidget(s_del)

        # Instructors table
        self.table_instructors = QTableWidget(0, 5)
        self.table_instructors.setHorizontalHeaderLabels(["ID", "Name", "Age", "Email", "Courses"])
        i_actions = QHBoxLayout()
        i_edit = QPushButton("Edit Selected")
        i_del = QPushButton("Delete Selected")
        i_edit.clicked.connect(lambda: self.on_edit("instructor"))
        i_del.clicked.connect(lambda: self.on_delete("instructor"))
        i_actions.addWidget(i_edit)
        i_actions.addWidget(i_del)

        # Courses table
        self.table_courses = QTableWidget(0, 4)
        self.table_courses.setHorizontalHeaderLabels(["ID", "Name", "Instructor", "Enrolled"])
        c_actions = QHBoxLayout()
        c_edit = QPushButton("Edit Selected")
        c_del = QPushButton("Delete Selected")
        c_edit.clicked.connect(lambda: self.on_edit("course"))
        c_del.clicked.connect(lambda: self.on_delete("course"))
        c_actions.addWidget(c_edit)
        c_actions.addWidget(c_del)

        # Add to grid
        grid.addWidget(QLabel("Students"), 0, 0)
        grid.addWidget(self.table_students, 1, 0)
        grid.addLayout(s_actions, 2, 0)
        grid.addWidget(QLabel("Instructors"), 0, 1)
        grid.addWidget(self.table_instructors, 1, 1)
        grid.addLayout(i_actions, 2, 1)
        grid.addWidget(QLabel("Courses"), 3, 0, 1, 2)
        grid.addWidget(self.table_courses, 4, 0, 1, 2)
        grid.addLayout(c_actions, 5, 0, 1, 2)

        root_layout.addLayout(grid)

        # Bottom Save/Load/DB
        bl = QHBoxLayout()
        save_btn = QPushButton("Save")
        load_btn = QPushButton("Load")
        reload_btn = QPushButton("Reload DB")
        backup_btn = QPushButton("Backup DB")
        export_btn = QPushButton("Export to CSV")
        save_btn.clicked.connect(self.on_save)
        load_btn.clicked.connect(self.on_load)
        reload_btn.clicked.connect(self.refresh_all_views)
        backup_btn.clicked.connect(self._on_backup_db)
        export_btn.clicked.connect(self.export_to_csv)
        bl.addWidget(save_btn)
        bl.addWidget(load_btn)
        bl.addWidget(reload_btn)
        bl.addWidget(backup_btn)
        bl.addWidget(export_btn)
        root_layout.addLayout(bl)

        self.refresh_all_views()

    # ---------------- Helpers ----------------
    def _combo_display(self, id_: str, name: str) -> str:
        """Format ID and name for display in combo boxes.
        
        Creates a standardized display format for combo box items by
        combining ID and name with a separator.
        
        :param id_: The unique identifier (student ID, course ID, etc.)
        :type id_: str
        :param name: The display name (student name, course name, etc.)
        :type name: str
        :returns: Formatted string in the format "ID - Name"
        :rtype: str
        """
        return f"{id_} - {name}"

    def _parse_combo_id(self, text: str) -> str:
        """Extract ID from combo box display text.
        
        Parses the combo box display format to extract just the ID portion,
        handling empty strings gracefully.
        
        :param text: Combo box text in format "ID - Name" or empty string
        :type text: str
        :returns: The extracted ID or empty string if parsing fails
        :rtype: str
        """
        return text.split(" - ")[0] if text else ""

    def _clear_search(self):
        """Clear the search input and refresh all data views.
        
        Resets the search query to empty string and triggers a complete
        refresh of all table views to show unfiltered data.
        """
        self.search_q.setText("")
        self.refresh_all_views()

    def _on_backup_db(self):
        """Create a backup copy of the database.
        
        Opens a file dialog for the user to select backup location and filename,
        then creates a copy of the current database file.
        
        :raises Exception: If backup operation fails due to file system errors
        """
        path, _ = QFileDialog.getSaveFileName(self, "Backup DB", "", "SQLite DB (*.db);;All Files (*.*)")
        if not path:
            return
        try:
            self.db.backup(path)
            QMessageBox.information(self, "Backup", "Database backup created.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _matches_search(self, *fields) -> bool:
        """Check if any of the provided fields match the current search query.
        
        Performs case-insensitive substring matching against the current search query.
        Returns True if no search query is active or if any field contains the query.
        
        :param fields: Variable number of field values to search within
        :type fields: Any
        :returns: True if search query matches any field or no query is active
        :rtype: bool
        """
        q = self.search_q.text().strip().lower()
        if not q:
            return True
        for f in fields:
            if f is None:
                continue
            if q in str(f).lower():
                return True
        return False

    def _refresh_instructor_combo(self):
        """Refresh instructor combo boxes with current database data.
        
        Retrieves all instructors from the database and updates the combo box
        with formatted display strings. Note: Contains duplicate clear/addItems
        calls that should be cleaned up.
        """
        instructors = self.db.list_instructors()
        items = [self._combo_display(ins['instructor_id'], ins['name']) for ins in instructors]
        self.c_instructor.clear()
        self.c_instructor.addItems(items)
        self.c_instructor.clear()
        self.c_instructor.addItems(items)

    def _refresh_student_combo(self):
        """Refresh student combo boxes with current database data.
        
        Retrieves all students from the database and updates the student
        selection combo box with formatted display strings.
        """
        students = self.db.list_students()
        items = [self._combo_display(s['student_id'], s['name']) for s in students]
        self.sel_student.clear()
        self.sel_student.addItems(items)

    def _refresh_course_combos(self):
        """Refresh all course-related combo boxes with current database data.
        
        Updates both student registration and instructor assignment combo boxes
        with the latest course information from the database.
        """
        courses = self.db.list_courses()
        items = [self._combo_display(c['course_id'], c['course_name']) for c in courses]
        self.sel_course_for_student.clear()
        self.sel_course_for_student.addItems(items)
        self.sel_course_for_instructor.clear()
        self.sel_course_for_instructor.addItems(items)

    # ---------------- Add actions ----------------
    def on_add_student(self):
        """Add a new student to the database.
        
        Validates form input, creates a Student model instance for validation,
        adds the student to the database, clears the form, and refreshes the UI.
        Shows success or error messages to the user.
        
        :raises ValueError: If required fields are missing or validation fails
        :raises Exception: If database operation fails
        """
        try:
            name = self.s_name.text().strip()
            age = int(self.s_age.text().strip())
            email = self.s_email.text().strip()
            sid = self.s_id.text().strip()
            if not sid:
                raise ValueError("Student ID is required.")
            
            # Validate using model
            stu = Student(name, age, email, sid)
            
            # Add to database
            self.db.add_student(sid, stu.name, stu.age, stu._email)
            
            # Clear form
            self.s_name.clear()
            self.s_age.clear()
            self.s_email.clear()
            self.s_id.clear()
            
            # Refresh UI
            self._refresh_student_combo()
            self.refresh_all_views()
            QMessageBox.information(self, "Success", "Student added.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_add_instructor(self):
        """Add a new instructor to the database.
        
        Validates form input, creates an Instructor model instance for validation,
        adds the instructor to the database, clears the form, and refreshes the UI.
        Shows success or error messages to the user.
        
        :raises ValueError: If required fields are missing or validation fails
        :raises Exception: If database operation fails
        """
        try:
            name = self.i_name.text().strip()
            age = int(self.i_age.text().strip())
            email = self.i_email.text().strip()
            iid = self.i_id.text().strip()
            if not iid:
                raise ValueError("Instructor ID is required.")
            
            # Validate using model
            ins = Instructor(name, age, email, iid)
            
            # Add to database
            self.db.add_instructor(iid, ins.name, ins.age, ins._email)
            
            # Clear form
            self.i_name.clear()
            self.i_age.clear()
            self.i_email.clear()
            self.i_id.clear()
            
            # Refresh UI
            self._refresh_instructor_combo()
            self.refresh_all_views()
            QMessageBox.information(self, "Success", "Instructor added.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_add_course(self):
        """Add a new course to the database.
        
        Validates form input including instructor selection, adds the course
        to the database with assigned instructor, clears the form, and refreshes the UI.
        Shows success or error messages to the user.
        
        :raises ValueError: If required fields are missing or no instructor is selected
        :raises Exception: If database operation fails
        """
        try:
            name = self.c_name.text().strip()
            cid = self.c_id.text().strip()
            iid = self._parse_combo_id(self.c_instructor.currentText())
            if not cid:
                raise ValueError("Course ID is required.")
            if not iid:
                raise ValueError("Select a valid instructor.")
            
            # Add to database
            self.db.add_course(cid, name, iid)
            
            # Clear form
            self.c_name.clear()
            self.c_id.clear()
            self.c_instructor.setCurrentIndex(-1)
            
            # Refresh UI
            self._refresh_course_combos()
            self.refresh_all_views()
            QMessageBox.information(self, "Success", "Course added.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ---------------- Relations ----------------
    def on_register_student(self):
        """Register a selected student to a selected course.
        
        Validates that both student and course are selected, performs the
        registration in the database, and refreshes the UI to reflect changes.
        Shows success or error messages to the user.
        
        :raises ValueError: If student or course selection is invalid
        :raises Exception: If database operation fails
        """
        try:
            sid = self._parse_combo_id(self.sel_student.currentText())
            cid = self._parse_combo_id(self.sel_course_for_student.currentText())
            if not sid:
                raise ValueError("Select a valid student.")
            if not cid:
                raise ValueError("Select a valid course.")
            
            # Register in database
            self.db.register_student(sid, cid)
            
            # Refresh UI
            self.refresh_all_views()
            QMessageBox.information(self, "Success", "Student registered to course.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_assign_instructor(self):
        """Assign a selected instructor to a selected course.
        
        Validates that both course and instructor are selected, performs the
        assignment in the database, and refreshes the UI to reflect changes.
        Shows success or error messages to the user.
        
        :raises ValueError: If course or instructor selection is invalid
        :raises Exception: If database operation fails
        """
        try:
            cid = self._parse_combo_id(self.sel_course_for_instructor.currentText())
            iid = self._parse_combo_id(self.c_instructor.currentText())
            if not cid:
                raise ValueError("Select a valid course.")
            if not iid:
                raise ValueError("Select a valid instructor.")
            
            # Assign in database
            self.db.assign_instructor(cid, iid)
            
            # Refresh UI
            self.refresh_all_views()
            QMessageBox.information(self, "Success", "Instructor assigned to course.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ---------------- Views ----------------
    def refresh_all_views(self):
        """Refresh all data views and combo boxes with current database information.
        
        Updates all three data tables (students, instructors, courses) and all
        combo boxes to reflect the current state of the database. This method
        is called after any data modification operation.
        """
        self._fill_students_table()
        self._fill_instructors_table()
        self._fill_courses_table()
        self._refresh_student_combo()
        self._refresh_course_combos()
        self._refresh_instructor_combo()

    def _fill_students_table(self):
        """Populate the students table with current database data.
        
        Clears the existing table content and repopulates it with student records
        from the database. Applies current search filter and displays student
        information including registered courses.
        """
        self.table_students.setRowCount(0)
        students = self.db.list_students()
        for s in students:
            if not self._matches_search(s['student_id'], s['name'], s['email'], s.get('registered_courses', '')):
                continue
            row = self.table_students.rowCount()
            self.table_students.insertRow(row)
            self.table_students.setItem(row, 0, QTableWidgetItem(s['student_id']))
            self.table_students.setItem(row, 1, QTableWidgetItem(s['name']))
            self.table_students.setItem(row, 2, QTableWidgetItem(str(s['age'])))
            self.table_students.setItem(row, 3, QTableWidgetItem(s['email']))
            courses = s.get('registered_courses', '') or ''
            self.table_students.setItem(row, 4, QTableWidgetItem(courses))

    def _fill_instructors_table(self):
        """Populate the instructors table with current database data.
        
        Clears the existing table content and repopulates it with instructor records
        from the database. Applies current search filter and displays instructor
        information including assigned courses.
        """
        self.table_instructors.setRowCount(0)
        instructors = self.db.list_instructors()
        for i in instructors:
            if not self._matches_search(i['instructor_id'], i['name'], i['email'], i.get('assigned_courses', '')):
                continue
            row = self.table_instructors.rowCount()
            self.table_instructors.insertRow(row)
            self.table_instructors.setItem(row, 0, QTableWidgetItem(i['instructor_id']))
            self.table_instructors.setItem(row, 1, QTableWidgetItem(i['name']))
            self.table_instructors.setItem(row, 2, QTableWidgetItem(str(i['age'])))
            self.table_instructors.setItem(row, 3, QTableWidgetItem(i['email']))
            courses = i.get('assigned_courses', '') or ''
            self.table_instructors.setItem(row, 4, QTableWidgetItem(courses))

    def _fill_courses_table(self):
        """Populate the courses table with current database data.
        
        Clears the existing table content and repopulates it with course records
        from the database. Applies current search filter and displays course
        information including assigned instructor and enrollment count.
        """
        self.table_courses.setRowCount(0)
        courses = self.db.list_courses()
        for c in courses:
            inst_text = f"{c['instructor_id']} - {c.get('instructor_name', '')}" if c.get('instructor_id') else ""
            enrolled = len(c.get('enrolled_student_ids', '').split(',')) if c.get('enrolled_student_ids') else 0
            if not self._matches_search(c['course_id'], c['course_name'], inst_text, enrolled):
                continue
            row = self.table_courses.rowCount()
            self.table_courses.insertRow(row)
            self.table_courses.setItem(row, 0, QTableWidgetItem(c['course_id']))
            self.table_courses.setItem(row, 1, QTableWidgetItem(c['course_name']))
            self.table_courses.setItem(row, 2, QTableWidgetItem(inst_text))
            self.table_courses.setItem(row, 3, QTableWidgetItem(str(enrolled)))

    # ---------------- Edit/Delete ----------------
    def _get_selected_id(self, table: QTableWidget) -> str:
        """Extract the ID from the currently selected table row.
        
        Gets the ID value from the first column of the currently selected row
        in the specified table widget.
        
        :param table: The table widget to get selection from
        :type table: QTableWidget
        :returns: The ID of the selected item or empty string if no selection
        :rtype: str
        """
        row = table.currentRow()
        if row < 0:
            return ""
        item = table.item(row, 0)
        return item.text() if item else ""

    def on_delete(self, kind: str):
        """Delete a selected record from the database.
        
        Handles deletion of students, instructors, or courses based on the kind parameter.
        Performs validation checks (e.g., preventing instructor deletion if assigned to courses)
        and refreshes the UI after successful deletion.
        
        :param kind: Type of record to delete ('student', 'instructor', or 'course')
        :type kind: str
        :raises ValueError: If no record is selected or deletion constraints are violated
        :raises Exception: If database operation fails
        """
        try:
            if kind == "student":
                sid = self._get_selected_id(self.table_students)
                if not sid:
                    raise ValueError("Select a student.")
                self.db.delete_student(sid)
            elif kind == "instructor":
                iid = self._get_selected_id(self.table_instructors)
                if not iid:
                    raise ValueError("Select an instructor.")
                # Check if instructor is assigned to any course
                courses = self.db.list_courses()
                for c in courses:
                    if c.get('instructor_id') == iid:
                        raise ValueError("Can't delete instructor assigned to courses. Reassign first.")
                self.db.delete_instructor(iid)
            elif kind == "course":
                cid = self._get_selected_id(self.table_courses)
                if not cid:
                    raise ValueError("Select a course.")
                self.db.delete_course(cid)
            else:
                return
            self.refresh_all_views()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_edit(self, kind: str):
        """Open edit dialog for the selected record.
        
        Creates and displays an appropriate edit dialog based on the record type.
        For students and instructors, uses the generic EditDialog. For courses,
        creates a custom dialog with instructor selection capability.
        
        :param kind: Type of record to edit ('student', 'instructor', or 'course')
        :type kind: str
        :raises ValueError: If no record is selected or record not found
        :raises Exception: If database operation fails
        """
        try:
            if kind == "student":
                sid = self._get_selected_id(self.table_students)
                if not sid:
                    raise ValueError("Select a student.")
                student = self.db.get_student(sid)
                if not student:
                    raise ValueError("Student not found.")
                dlg = EditDialog("Edit Student", {
                    "Name": student['name'], 
                    "Age": str(student['age']), 
                    "Email": student['email']
                }, self)
                if dlg.exec_() == QDialog.Accepted:
                    vals = dlg.get_values()
                    # Validate using model
                    tmp = Student(vals["Name"], int(vals["Age"]), vals["Email"], sid)
                    # Update in database
                    self.db.update_student(sid, tmp.name, tmp.age, tmp._email)
                    self.refresh_all_views()
            elif kind == "instructor":
                iid = self._get_selected_id(self.table_instructors)
                if not iid:
                    raise ValueError("Select an instructor.")
                instructor = self.db.get_instructor(iid)
                if not instructor:
                    raise ValueError("Instructor not found.")
                dlg = EditDialog("Edit Instructor", {
                    "Name": instructor['name'], 
                    "Age": str(instructor['age']), 
                    "Email": instructor['email']
                }, self)
                if dlg.exec_() == QDialog.Accepted:
                    vals = dlg.get_values()
                    # Validate using model
                    tmp = Instructor(vals["Name"], int(vals["Age"]), vals["Email"], iid)
                    # Update in database
                    self.db.update_instructor(iid, tmp.name, tmp.age, tmp._email)
                    self.refresh_all_views()
            elif kind == "course":
                cid = self._get_selected_id(self.table_courses)
                if not cid:
                    raise ValueError("Select a course.")
                course = self.db.get_course(cid)
                if not course:
                    raise ValueError("Course not found.")
                # Course edit dialog (name + instructor combo)
                dlg = QDialog(self)
                dlg.setWindowTitle("Edit Course")
                fl = QFormLayout(dlg)
                name_le = QLineEdit(dlg)
                name_le.setText(course['course_name'])
                inst_cb = QComboBox(dlg)
                instructors = self.db.list_instructors()
                items = [self._combo_display(i['instructor_id'], i['name']) for i in instructors]
                inst_cb.addItems(items)
                # preselect current
                if course.get('instructor_id'):
                    cur = self._combo_display(course['instructor_id'], course.get('instructor_name', ''))
                    idx = inst_cb.findText(cur)
                    if idx >= 0:
                        inst_cb.setCurrentIndex(idx)
                fl.addRow("Course Name:", name_le)
                fl.addRow("Instructor:", inst_cb)
                hl = QHBoxLayout()
                ok_b = QPushButton("Save", dlg)
                ca_b = QPushButton("Cancel", dlg)
                ok_b.clicked.connect(dlg.accept)
                ca_b.clicked.connect(dlg.reject)
                hl.addWidget(ok_b)
                hl.addWidget(ca_b)
                fl.addRow(hl)
                if dlg.exec_() == QDialog.Accepted:
                    new_iid = self._parse_combo_id(inst_cb.currentText())
                    # Update in database
                    self.db.update_course(cid, name=name_le.text().strip(), instructor_id=new_iid)
                    self.refresh_all_views()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ---------------- Save / Load ----------------
    def on_save(self):
        """Export all data to a JSON file.
        
        Opens a file dialog for the user to select save location, then exports
        all students, instructors, and courses data to a JSON format file.
        
        :raises Exception: If file writing operation fails
        """
        path, _ = QFileDialog.getSaveFileName(self, "Save", "", "JSON Files (*.json)")
        if not path:
            return
        try:
            data = {
                "students": self.db.list_students(),
                "instructors": self.db.list_instructors(),
                "courses": self.db.list_courses(),
            }
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            QMessageBox.information(self, "Saved", "Data saved successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def on_load(self):
        """Import data from a JSON file.
        
        Opens a file dialog for the user to select a JSON file, clears the current
        database, and loads the data from the file. Handles the proper order of
        loading (instructors first, then students, courses, and finally registrations).
        
        :raises Exception: If file reading or database operation fails
        """
        path, _ = QFileDialog.getOpenFileName(self, "Load", "", "JSON Files (*.json)")
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            # Clear database
            self.db.clear_all()
            
            # Load instructors first
            for ins in data.get("instructors", []):
                self.db.add_instructor(ins['instructor_id'], ins['name'], ins['age'], ins['email'])
            
            # Load students
            for s in data.get("students", []):
                self.db.add_student(s['student_id'], s['name'], s['age'], s['email'])
            
            # Load courses
            for c in data.get("courses", []):
                self.db.add_course(c['course_id'], c['course_name'], c.get('instructor_id'))
            
            # Load registrations
            for s in data.get("students", []):
                for cid in s.get('registered_courses', []):
                    if cid:  # Skip empty strings
                        self.db.register_student(s['student_id'], cid)
            
            self.refresh_all_views()
            QMessageBox.information(self, "Loaded", "Data loaded successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
            
    def export_to_csv(self):
        """Export all records to separate CSV files.
        
        Opens a directory selection dialog and creates three CSV files:
        - students.csv: Student records with registered courses
        - instructors.csv: Instructor records with assigned courses
        - courses.csv: Course records with instructor and enrollment information
        
        :raises Exception: If directory selection is cancelled or file writing fails
        """
        """Export records to CSV files."""
        try:
            directory = QFileDialog.getExistingDirectory(self, "Select Directory to Save CSV Files")
            if not directory:
                return
                
            # Export students
            students_path = os.path.join(directory, "students.csv")
            with open(students_path, "w", encoding="utf-8") as f:
                f.write("ID,Name,Age,Email,Courses\n")
                for s in self.db.list_students():
                    courses = s.get('registered_courses', '') or ''
                    f.write(f'"{s["student_id"]}","{s["name"]}",{s["age"]},"{s["email"]}","{courses}"\n')
                    
            # Export instructors
            instructors_path = os.path.join(directory, "instructors.csv")
            with open(instructors_path, "w", encoding="utf-8") as f:
                f.write("ID,Name,Age,Email,Courses\n")
                for i in self.db.list_instructors():
                    courses = i.get('assigned_courses', '') or ''
                    f.write(f'"{i["instructor_id"]}","{i["name"]}",{i["age"]},"{i["email"]}","{courses}"\n')
                    
            # Export courses
            courses_path = os.path.join(directory, "courses.csv")
            with open(courses_path, "w", encoding="utf-8") as f:
                f.write("ID,Name,Instructor,Enrolled\n")
                for c in self.db.list_courses():
                    inst_text = f"{c['instructor_id']} - {c.get('instructor_name', '')}" if c.get('instructor_id') else ""
                    enrolled = len(c.get('enrolled_student_ids', '').split(',')) if c.get('enrolled_student_ids') else 0
                    f.write(f'"{c["course_id"]}","{c["course_name"]}","{inst_text}",{enrolled}\n')
                    
            QMessageBox.information(self, "Export Complete", f"Data exported to CSV files in {directory}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to export data: {str(e)}")


def main():
    """Initialize and run the PyQt5 School Management System application.
    
    Creates the QApplication instance, initializes the main window,
    displays it with appropriate size, and starts the event loop.
    
    :raises SystemExit: When the application is closed
    """
    app = QApplication(sys.argv)
    w = MainWindow()
    w.resize(1100, 700)
    w.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()