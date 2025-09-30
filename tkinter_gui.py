"""
Tkinter GUI for Student Management System.
Provides interface for managing students, instructors, and courses.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from datetime import datetime


class StudentManagementGUI:
    """Main GUI application using Tkinter."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System - Tkinter")
        self.root.geometry("900x600")
        
        self.db = Database()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_students_tab()
        self.create_instructors_tab()
        self.create_courses_tab()
        
    def create_students_tab(self):
        """Create the students management tab."""
        students_frame = ttk.Frame(self.notebook)
        self.notebook.add(students_frame, text="Students")
        
        # Input frame
        input_frame = ttk.LabelFrame(students_frame, text="Add/Edit Student", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Input fields
        ttk.Label(input_frame, text="Name:").grid(row=0, column=0, sticky='w', pady=5)
        self.student_name_entry = ttk.Entry(input_frame, width=30)
        self.student_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Age:").grid(row=0, column=2, sticky='w', pady=5)
        self.student_age_entry = ttk.Entry(input_frame, width=10)
        self.student_age_entry.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Email:").grid(row=1, column=0, sticky='w', pady=5)
        self.student_email_entry = ttk.Entry(input_frame, width=30)
        self.student_email_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Buttons
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=1, column=2, columnspan=2, padx=5, pady=5)
        
        ttk.Button(btn_frame, text="Add Student", command=self.add_student).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Update Student", command=self.update_student).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_student_form).pack(side='left', padx=2)
        
        # Treeview for displaying students
        list_frame = ttk.LabelFrame(students_frame, text="Students List", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Create treeview
        self.students_tree = ttk.Treeview(list_frame, columns=('ID', 'Name', 'Age', 'Email'), 
                                          show='headings', yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.students_tree.yview)
        
        self.students_tree.heading('ID', text='ID')
        self.students_tree.heading('Name', text='Name')
        self.students_tree.heading('Age', text='Age')
        self.students_tree.heading('Email', text='Email')
        
        self.students_tree.column('ID', width=50)
        self.students_tree.column('Name', width=200)
        self.students_tree.column('Age', width=80)
        self.students_tree.column('Email', width=250)
        
        self.students_tree.pack(fill='both', expand=True)
        self.students_tree.bind('<ButtonRelease-1>', self.on_student_select)
        
        # Action buttons
        action_frame = ttk.Frame(students_frame)
        action_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(action_frame, text="Delete Selected", command=self.delete_student).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Refresh", command=self.load_students).pack(side='left', padx=5)
        
        # Load initial data
        self.load_students()
    
    def create_instructors_tab(self):
        """Create the instructors management tab."""
        instructors_frame = ttk.Frame(self.notebook)
        self.notebook.add(instructors_frame, text="Instructors")
        
        # Input frame
        input_frame = ttk.LabelFrame(instructors_frame, text="Add/Edit Instructor", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Input fields
        ttk.Label(input_frame, text="Name:").grid(row=0, column=0, sticky='w', pady=5)
        self.instructor_name_entry = ttk.Entry(input_frame, width=30)
        self.instructor_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Email:").grid(row=0, column=2, sticky='w', pady=5)
        self.instructor_email_entry = ttk.Entry(input_frame, width=30)
        self.instructor_email_entry.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Department:").grid(row=1, column=0, sticky='w', pady=5)
        self.instructor_dept_entry = ttk.Entry(input_frame, width=30)
        self.instructor_dept_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Buttons
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=1, column=2, columnspan=2, padx=5, pady=5)
        
        ttk.Button(btn_frame, text="Add Instructor", command=self.add_instructor).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Update Instructor", command=self.update_instructor).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_instructor_form).pack(side='left', padx=2)
        
        # Treeview for displaying instructors
        list_frame = ttk.LabelFrame(instructors_frame, text="Instructors List", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Create treeview
        self.instructors_tree = ttk.Treeview(list_frame, columns=('ID', 'Name', 'Email', 'Department'), 
                                             show='headings', yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.instructors_tree.yview)
        
        self.instructors_tree.heading('ID', text='ID')
        self.instructors_tree.heading('Name', text='Name')
        self.instructors_tree.heading('Email', text='Email')
        self.instructors_tree.heading('Department', text='Department')
        
        self.instructors_tree.column('ID', width=50)
        self.instructors_tree.column('Name', width=200)
        self.instructors_tree.column('Email', width=250)
        self.instructors_tree.column('Department', width=150)
        
        self.instructors_tree.pack(fill='both', expand=True)
        self.instructors_tree.bind('<ButtonRelease-1>', self.on_instructor_select)
        
        # Action buttons
        action_frame = ttk.Frame(instructors_frame)
        action_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(action_frame, text="Delete Selected", command=self.delete_instructor).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Refresh", command=self.load_instructors).pack(side='left', padx=5)
        
        # Load initial data
        self.load_instructors()
    
    def create_courses_tab(self):
        """Create the courses management tab."""
        courses_frame = ttk.Frame(self.notebook)
        self.notebook.add(courses_frame, text="Courses")
        
        # Input frame
        input_frame = ttk.LabelFrame(courses_frame, text="Add/Edit Course", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Input fields
        ttk.Label(input_frame, text="Course Name:").grid(row=0, column=0, sticky='w', pady=5)
        self.course_name_entry = ttk.Entry(input_frame, width=30)
        self.course_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Course Code:").grid(row=0, column=2, sticky='w', pady=5)
        self.course_code_entry = ttk.Entry(input_frame, width=15)
        self.course_code_entry.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Instructor:").grid(row=1, column=0, sticky='w', pady=5)
        self.course_instructor_combo = ttk.Combobox(input_frame, width=28, state='readonly')
        self.course_instructor_combo.grid(row=1, column=1, padx=5, pady=5)
        self.load_instructors_combo()
        
        # Buttons
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=1, column=2, columnspan=2, padx=5, pady=5)
        
        ttk.Button(btn_frame, text="Add Course", command=self.add_course).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Update Course", command=self.update_course).pack(side='left', padx=2)
        ttk.Button(btn_frame, text="Clear", command=self.clear_course_form).pack(side='left', padx=2)
        
        # Treeview for displaying courses
        list_frame = ttk.LabelFrame(courses_frame, text="Courses List", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        # Create treeview
        self.courses_tree = ttk.Treeview(list_frame, columns=('ID', 'Course Name', 'Code', 'Instructor'), 
                                         show='headings', yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.courses_tree.yview)
        
        self.courses_tree.heading('ID', text='ID')
        self.courses_tree.heading('Course Name', text='Course Name')
        self.courses_tree.heading('Code', text='Code')
        self.courses_tree.heading('Instructor', text='Instructor')
        
        self.courses_tree.column('ID', width=50)
        self.courses_tree.column('Course Name', width=250)
        self.courses_tree.column('Code', width=100)
        self.courses_tree.column('Instructor', width=200)
        
        self.courses_tree.pack(fill='both', expand=True)
        self.courses_tree.bind('<ButtonRelease-1>', self.on_course_select)
        
        # Action buttons
        action_frame = ttk.Frame(courses_frame)
        action_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(action_frame, text="Delete Selected", command=self.delete_course).pack(side='left', padx=5)
        ttk.Button(action_frame, text="Refresh", command=self.load_courses).pack(side='left', padx=5)
        
        # Load initial data
        self.load_courses()
    
    # Student operations
    def load_students(self):
        """Load students into the treeview."""
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        
        students = self.db.get_all_students()
        for student in students:
            self.students_tree.insert('', 'end', values=student)
    
    def add_student(self):
        """Add a new student."""
        name = self.student_name_entry.get().strip()
        age = self.student_age_entry.get().strip()
        email = self.student_email_entry.get().strip()
        
        if not name or not age or not email:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Error", "Age must be a number!")
            return
        
        student_id = self.db.add_student(name, age, email)
        if student_id:
            messagebox.showinfo("Success", "Student added successfully!")
            self.clear_student_form()
            self.load_students()
        else:
            messagebox.showerror("Error", "Email already exists or database error!")
    
    def update_student(self):
        """Update selected student."""
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a student to update!")
            return
        
        student_id = self.students_tree.item(selected[0])['values'][0]
        name = self.student_name_entry.get().strip()
        age = self.student_age_entry.get().strip()
        email = self.student_email_entry.get().strip()
        
        if not name or not age or not email:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Error", "Age must be a number!")
            return
        
        if self.db.update_student(student_id, name, age, email):
            messagebox.showinfo("Success", "Student updated successfully!")
            self.clear_student_form()
            self.load_students()
        else:
            messagebox.showerror("Error", "Email already exists or database error!")
    
    def delete_student(self):
        """Delete selected student."""
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a student to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this student?"):
            student_id = self.students_tree.item(selected[0])['values'][0]
            if self.db.delete_student(student_id):
                messagebox.showinfo("Success", "Student deleted successfully!")
                self.clear_student_form()
                self.load_students()
            else:
                messagebox.showerror("Error", "Failed to delete student!")
    
    def on_student_select(self, event):
        """Handle student selection."""
        selected = self.students_tree.selection()
        if selected:
            values = self.students_tree.item(selected[0])['values']
            self.student_name_entry.delete(0, tk.END)
            self.student_name_entry.insert(0, values[1])
            self.student_age_entry.delete(0, tk.END)
            self.student_age_entry.insert(0, values[2])
            self.student_email_entry.delete(0, tk.END)
            self.student_email_entry.insert(0, values[3])
    
    def clear_student_form(self):
        """Clear student form fields."""
        self.student_name_entry.delete(0, tk.END)
        self.student_age_entry.delete(0, tk.END)
        self.student_email_entry.delete(0, tk.END)
    
    # Instructor operations
    def load_instructors(self):
        """Load instructors into the treeview."""
        for item in self.instructors_tree.get_children():
            self.instructors_tree.delete(item)
        
        instructors = self.db.get_all_instructors()
        for instructor in instructors:
            self.instructors_tree.insert('', 'end', values=instructor)
    
    def load_instructors_combo(self):
        """Load instructors into combobox."""
        instructors = self.db.get_all_instructors()
        self.instructor_map = {f"{i[1]} (ID: {i[0]})": i[0] for i in instructors}
        self.course_instructor_combo['values'] = list(self.instructor_map.keys())
    
    def add_instructor(self):
        """Add a new instructor."""
        name = self.instructor_name_entry.get().strip()
        email = self.instructor_email_entry.get().strip()
        department = self.instructor_dept_entry.get().strip()
        
        if not name or not email or not department:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        instructor_id = self.db.add_instructor(name, email, department)
        if instructor_id:
            messagebox.showinfo("Success", "Instructor added successfully!")
            self.clear_instructor_form()
            self.load_instructors()
            self.load_instructors_combo()
        else:
            messagebox.showerror("Error", "Email already exists or database error!")
    
    def update_instructor(self):
        """Update selected instructor."""
        selected = self.instructors_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an instructor to update!")
            return
        
        instructor_id = self.instructors_tree.item(selected[0])['values'][0]
        name = self.instructor_name_entry.get().strip()
        email = self.instructor_email_entry.get().strip()
        department = self.instructor_dept_entry.get().strip()
        
        if not name or not email or not department:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        if self.db.update_instructor(instructor_id, name, email, department):
            messagebox.showinfo("Success", "Instructor updated successfully!")
            self.clear_instructor_form()
            self.load_instructors()
            self.load_instructors_combo()
        else:
            messagebox.showerror("Error", "Email already exists or database error!")
    
    def delete_instructor(self):
        """Delete selected instructor."""
        selected = self.instructors_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an instructor to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this instructor?"):
            instructor_id = self.instructors_tree.item(selected[0])['values'][0]
            if self.db.delete_instructor(instructor_id):
                messagebox.showinfo("Success", "Instructor deleted successfully!")
                self.clear_instructor_form()
                self.load_instructors()
                self.load_instructors_combo()
            else:
                messagebox.showerror("Error", "Failed to delete instructor!")
    
    def on_instructor_select(self, event):
        """Handle instructor selection."""
        selected = self.instructors_tree.selection()
        if selected:
            values = self.instructors_tree.item(selected[0])['values']
            self.instructor_name_entry.delete(0, tk.END)
            self.instructor_name_entry.insert(0, values[1])
            self.instructor_email_entry.delete(0, tk.END)
            self.instructor_email_entry.insert(0, values[2])
            self.instructor_dept_entry.delete(0, tk.END)
            self.instructor_dept_entry.insert(0, values[3])
    
    def clear_instructor_form(self):
        """Clear instructor form fields."""
        self.instructor_name_entry.delete(0, tk.END)
        self.instructor_email_entry.delete(0, tk.END)
        self.instructor_dept_entry.delete(0, tk.END)
    
    # Course operations
    def load_courses(self):
        """Load courses into the treeview."""
        for item in self.courses_tree.get_children():
            self.courses_tree.delete(item)
        
        courses = self.db.get_all_courses()
        for course in courses:
            # course: (course_id, course_name, course_code, instructor_name, instructor_id)
            display_values = (course[0], course[1], course[2], course[3] if course[3] else "Not assigned")
            self.courses_tree.insert('', 'end', values=display_values)
    
    def add_course(self):
        """Add a new course."""
        course_name = self.course_name_entry.get().strip()
        course_code = self.course_code_entry.get().strip()
        instructor_selection = self.course_instructor_combo.get()
        
        if not course_name or not course_code:
            messagebox.showerror("Error", "Course name and code are required!")
            return
        
        instructor_id = None
        if instructor_selection:
            instructor_id = self.instructor_map.get(instructor_selection)
        
        course_id = self.db.add_course(course_name, course_code, instructor_id)
        if course_id:
            messagebox.showinfo("Success", "Course added successfully!")
            self.clear_course_form()
            self.load_courses()
        else:
            messagebox.showerror("Error", "Course code already exists or database error!")
    
    def update_course(self):
        """Update selected course."""
        selected = self.courses_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a course to update!")
            return
        
        course_id = self.courses_tree.item(selected[0])['values'][0]
        course_name = self.course_name_entry.get().strip()
        course_code = self.course_code_entry.get().strip()
        instructor_selection = self.course_instructor_combo.get()
        
        if not course_name or not course_code:
            messagebox.showerror("Error", "Course name and code are required!")
            return
        
        instructor_id = None
        if instructor_selection:
            instructor_id = self.instructor_map.get(instructor_selection)
        
        if self.db.update_course(course_id, course_name, course_code, instructor_id):
            messagebox.showinfo("Success", "Course updated successfully!")
            self.clear_course_form()
            self.load_courses()
        else:
            messagebox.showerror("Error", "Course code already exists or database error!")
    
    def delete_course(self):
        """Delete selected course."""
        selected = self.courses_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a course to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this course?"):
            course_id = self.courses_tree.item(selected[0])['values'][0]
            if self.db.delete_course(course_id):
                messagebox.showinfo("Success", "Course deleted successfully!")
                self.clear_course_form()
                self.load_courses()
            else:
                messagebox.showerror("Error", "Failed to delete course!")
    
    def on_course_select(self, event):
        """Handle course selection."""
        selected = self.courses_tree.selection()
        if selected:
            values = self.courses_tree.item(selected[0])['values']
            course_id = values[0]
            
            # Get full course details
            course = self.db.get_course_by_id(course_id)
            if course:
                self.course_name_entry.delete(0, tk.END)
                self.course_name_entry.insert(0, course[1])
                self.course_code_entry.delete(0, tk.END)
                self.course_code_entry.insert(0, course[2])
                
                # Set instructor combo
                if course[4]:  # instructor_id
                    for key, value in self.instructor_map.items():
                        if value == course[4]:
                            self.course_instructor_combo.set(key)
                            break
                else:
                    self.course_instructor_combo.set('')
    
    def clear_course_form(self):
        """Clear course form fields."""
        self.course_name_entry.delete(0, tk.END)
        self.course_code_entry.delete(0, tk.END)
        self.course_instructor_combo.set('')
    
    def run(self):
        """Start the application."""
        self.root.mainloop()
    
    def __del__(self):
        """Cleanup when closing."""
        if hasattr(self, 'db'):
            self.db.close()


def main():
    """Main entry point for Tkinter GUI."""
    root = tk.Tk()
    app = StudentManagementGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
