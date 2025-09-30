"""
PyQt5 GUI for Course Registration System.
Provides interface for registering students to courses.
"""

import sys
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QComboBox, QPushButton, 
                             QTableWidget, QTableWidgetItem, QMessageBox,
                             QGroupBox, QDateEdit, QTabWidget)
from PyQt5.QtCore import Qt, QDate
from database import Database


class CourseRegistrationGUI(QMainWindow):
    """Main GUI application using PyQt5 for course registration."""
    
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("Course Registration System - PyQt5")
        self.setGeometry(100, 100, 1000, 700)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Create tabs
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Create registration tab
        self.create_registration_tab()
        
        # Create view registrations tab
        self.create_view_registrations_tab()
        
        self.show()
    
    def create_registration_tab(self):
        """Create the registration tab."""
        registration_widget = QWidget()
        layout = QVBoxLayout(registration_widget)
        
        # Registration form group
        form_group = QGroupBox("Register Student for Course")
        form_layout = QVBoxLayout()
        
        # Student selection
        student_layout = QHBoxLayout()
        student_layout.addWidget(QLabel("Select Student:"))
        self.student_combo = QComboBox()
        self.student_combo.setMinimumWidth(300)
        student_layout.addWidget(self.student_combo)
        student_layout.addStretch()
        form_layout.addLayout(student_layout)
        
        # Course selection
        course_layout = QHBoxLayout()
        course_layout.addWidget(QLabel("Select Course:"))
        self.course_combo = QComboBox()
        self.course_combo.setMinimumWidth(300)
        course_layout.addWidget(self.course_combo)
        course_layout.addStretch()
        form_layout.addLayout(course_layout)
        
        # Enrollment date
        date_layout = QHBoxLayout()
        date_layout.addWidget(QLabel("Enrollment Date:"))
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setMinimumWidth(150)
        date_layout.addWidget(self.date_edit)
        date_layout.addStretch()
        form_layout.addLayout(date_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        register_btn = QPushButton("Register Student")
        register_btn.clicked.connect(self.register_student)
        register_btn.setMinimumWidth(150)
        button_layout.addWidget(register_btn)
        
        refresh_btn = QPushButton("Refresh Data")
        refresh_btn.clicked.connect(self.load_registration_data)
        refresh_btn.setMinimumWidth(150)
        button_layout.addWidget(refresh_btn)
        button_layout.addStretch()
        form_layout.addLayout(button_layout)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Student's current courses group
        courses_group = QGroupBox("Selected Student's Current Courses")
        courses_layout = QVBoxLayout()
        
        self.student_courses_table = QTableWidget()
        self.student_courses_table.setColumnCount(5)
        self.student_courses_table.setHorizontalHeaderLabels(['Reg ID', 'Course', 'Code', 'Instructor', 'Date'])
        self.student_courses_table.horizontalHeader().setStretchLastSection(True)
        self.student_courses_table.setSelectionBehavior(QTableWidget.SelectRows)
        courses_layout.addWidget(self.student_courses_table)
        
        # Delete button
        delete_btn_layout = QHBoxLayout()
        delete_btn = QPushButton("Unregister Selected Course")
        delete_btn.clicked.connect(self.unregister_course)
        delete_btn.setMinimumWidth(200)
        delete_btn_layout.addWidget(delete_btn)
        delete_btn_layout.addStretch()
        courses_layout.addLayout(delete_btn_layout)
        
        courses_group.setLayout(courses_layout)
        layout.addWidget(courses_group)
        
        # Connect student selection change
        self.student_combo.currentIndexChanged.connect(self.on_student_changed)
        
        self.tabs.addTab(registration_widget, "Register for Course")
        
        # Load initial data
        self.load_registration_data()
    
    def create_view_registrations_tab(self):
        """Create the view all registrations tab."""
        view_widget = QWidget()
        layout = QVBoxLayout(view_widget)
        
        # Header
        header_layout = QHBoxLayout()
        header_layout.addWidget(QLabel("<h3>All Course Registrations</h3>"))
        header_layout.addStretch()
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_all_registrations)
        refresh_btn.setMinimumWidth(100)
        header_layout.addWidget(refresh_btn)
        layout.addLayout(header_layout)
        
        # Table for all registrations
        self.all_registrations_table = QTableWidget()
        self.all_registrations_table.setColumnCount(5)
        self.all_registrations_table.setHorizontalHeaderLabels(['Reg ID', 'Student', 'Course', 'Instructor', 'Date'])
        self.all_registrations_table.horizontalHeader().setStretchLastSection(True)
        self.all_registrations_table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.all_registrations_table)
        
        # Delete button
        delete_btn_layout = QHBoxLayout()
        delete_btn = QPushButton("Delete Selected Registration")
        delete_btn.clicked.connect(self.delete_registration)
        delete_btn.setMinimumWidth(200)
        delete_btn_layout.addWidget(delete_btn)
        delete_btn_layout.addStretch()
        layout.addLayout(delete_btn_layout)
        
        self.tabs.addTab(view_widget, "View All Registrations")
        
        # Load initial data
        self.load_all_registrations()
    
    def load_registration_data(self):
        """Load students and courses for registration."""
        # Load students
        self.student_combo.clear()
        students = self.db.get_all_students()
        self.student_map = {}
        for student in students:
            display_text = f"{student[1]} - {student[3]} (ID: {student[0]})"
            self.student_combo.addItem(display_text)
            self.student_map[display_text] = student[0]
        
        # Load courses
        self.course_combo.clear()
        courses = self.db.get_all_courses()
        self.course_map = {}
        for course in courses:
            instructor_name = course[3] if course[3] else "No Instructor"
            display_text = f"{course[1]} ({course[2]}) - {instructor_name} (ID: {course[0]})"
            self.course_combo.addItem(display_text)
            self.course_map[display_text] = course[0]
        
        # Load student's courses if student is selected
        if self.student_combo.count() > 0:
            self.on_student_changed()
    
    def on_student_changed(self):
        """Handle student selection change."""
        current_text = self.student_combo.currentText()
        if not current_text:
            return
        
        student_id = self.student_map.get(current_text)
        if student_id:
            self.load_student_courses(student_id)
    
    def load_student_courses(self, student_id):
        """Load courses for a specific student."""
        self.student_courses_table.setRowCount(0)
        registrations = self.db.get_student_registrations(student_id)
        
        for registration in registrations:
            row_position = self.student_courses_table.rowCount()
            self.student_courses_table.insertRow(row_position)
            
            # registration: (registration_id, course_id, course_name, course_code, instructor_name, enrollment_date)
            self.student_courses_table.setItem(row_position, 0, QTableWidgetItem(str(registration[0])))
            self.student_courses_table.setItem(row_position, 1, QTableWidgetItem(registration[2]))
            self.student_courses_table.setItem(row_position, 2, QTableWidgetItem(registration[3]))
            self.student_courses_table.setItem(row_position, 3, QTableWidgetItem(registration[4] if registration[4] else "N/A"))
            self.student_courses_table.setItem(row_position, 4, QTableWidgetItem(registration[5]))
        
        self.student_courses_table.resizeColumnsToContents()
    
    def register_student(self):
        """Register a student for a course."""
        student_text = self.student_combo.currentText()
        course_text = self.course_combo.currentText()
        
        if not student_text or not course_text:
            QMessageBox.warning(self, "Warning", "Please select both student and course!")
            return
        
        student_id = self.student_map.get(student_text)
        course_id = self.course_map.get(course_text)
        enrollment_date = self.date_edit.date().toString("yyyy-MM-dd")
        
        registration_id = self.db.register_student_for_course(student_id, course_id, enrollment_date)
        
        if registration_id:
            QMessageBox.information(self, "Success", "Student registered for course successfully!")
            self.load_student_courses(student_id)
            self.load_all_registrations()
        else:
            QMessageBox.critical(self, "Error", "Registration failed! Student may already be registered for this course.")
    
    def unregister_course(self):
        """Unregister student from selected course."""
        current_row = self.student_courses_table.currentRow()
        
        if current_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a course to unregister!")
            return
        
        registration_id = int(self.student_courses_table.item(current_row, 0).text())
        
        reply = QMessageBox.question(self, "Confirm", 
                                     "Are you sure you want to unregister from this course?",
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            if self.db.delete_registration(registration_id):
                QMessageBox.information(self, "Success", "Student unregistered successfully!")
                student_text = self.student_combo.currentText()
                student_id = self.student_map.get(student_text)
                self.load_student_courses(student_id)
                self.load_all_registrations()
            else:
                QMessageBox.critical(self, "Error", "Failed to unregister student!")
    
    def load_all_registrations(self):
        """Load all registrations into the table."""
        self.all_registrations_table.setRowCount(0)
        registrations = self.db.get_all_registrations()
        
        for registration in registrations:
            row_position = self.all_registrations_table.rowCount()
            self.all_registrations_table.insertRow(row_position)
            
            # registration: (registration_id, student_name, course_name, instructor_name, enrollment_date)
            self.all_registrations_table.setItem(row_position, 0, QTableWidgetItem(str(registration[0])))
            self.all_registrations_table.setItem(row_position, 1, QTableWidgetItem(registration[1]))
            self.all_registrations_table.setItem(row_position, 2, QTableWidgetItem(registration[2]))
            self.all_registrations_table.setItem(row_position, 3, QTableWidgetItem(registration[3] if registration[3] else "N/A"))
            self.all_registrations_table.setItem(row_position, 4, QTableWidgetItem(registration[4]))
        
        self.all_registrations_table.resizeColumnsToContents()
    
    def delete_registration(self):
        """Delete selected registration."""
        current_row = self.all_registrations_table.currentRow()
        
        if current_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a registration to delete!")
            return
        
        registration_id = int(self.all_registrations_table.item(current_row, 0).text())
        
        reply = QMessageBox.question(self, "Confirm", 
                                     "Are you sure you want to delete this registration?",
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            if self.db.delete_registration(registration_id):
                QMessageBox.information(self, "Success", "Registration deleted successfully!")
                self.load_all_registrations()
                # Refresh student courses if on registration tab
                if self.tabs.currentIndex() == 0 and self.student_combo.currentText():
                    student_text = self.student_combo.currentText()
                    student_id = self.student_map.get(student_text)
                    if student_id:
                        self.load_student_courses(student_id)
            else:
                QMessageBox.critical(self, "Error", "Failed to delete registration!")
    
    def closeEvent(self, event):
        """Handle window close event."""
        self.db.close()
        event.accept()


def main():
    """Main entry point for PyQt5 GUI."""
    app = QApplication(sys.argv)
    window = CourseRegistrationGUI()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
