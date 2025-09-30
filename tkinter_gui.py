import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from person import Person
from student import Student
from instructor import Instructor
from course import Course
from database import SchoolDatabase
import json

class SchoolManagementGUI:
    def __init__(self):
        # Basic Window Setup
        self.root = tk.Tk()
        self.root.title("School Management System")
        self.root.geometry("1200x800")
        self.root.configure(bg='lightblue')
        
        # Initialize database connection
        self.db = SchoolDatabase()
        
        self.setup_gui()
    
    def setup_gui(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_student_tab()
        self.create_instructor_tab()
        self.create_course_tab()
        self.create_registration_tab()
        self.create_display_tab()
        self.create_search_tab()
        
        # Add menu bar
        self.create_menu()
    
    def create_student_tab(self):
        student_frame = ttk.Frame(self.notebook)
        self.notebook.add(student_frame, text="Add Student")
        
        ttk.Label(student_frame, text="Student Name:").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        self.student_name_entry = ttk.Entry(student_frame, width=30)
        self.student_name_entry.grid(row=0, column=1, padx=10, pady=5)
        
        ttk.Label(student_frame, text="Age:").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        self.student_age_entry = ttk.Entry(student_frame, width=30)
        self.student_age_entry.grid(row=1, column=1, padx=10, pady=5)
        
        ttk.Label(student_frame, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky='w')
        self.student_email_entry = ttk.Entry(student_frame, width=30)
        self.student_email_entry.grid(row=2, column=1, padx=10, pady=5)
        
        ttk.Label(student_frame, text="Student ID:").grid(row=3, column=0, padx=10, pady=5, sticky='w')
        self.student_id_entry = ttk.Entry(student_frame, width=30)
        self.student_id_entry.grid(row=3, column=1, padx=10, pady=5)
        
        ttk.Button(student_frame, text="Add Student", command=self.add_student).grid(row=4, column=0, columnspan=2, pady=20)
    
    def create_instructor_tab(self):
        instructor_frame = ttk.Frame(self.notebook)
        self.notebook.add(instructor_frame, text="Add Instructor")
        
        ttk.Label(instructor_frame, text="Instructor Name:").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        self.instructor_name_entry = ttk.Entry(instructor_frame, width=30)
        self.instructor_name_entry.grid(row=0, column=1, padx=10, pady=5)
        
        ttk.Label(instructor_frame, text="Age:").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        self.instructor_age_entry = ttk.Entry(instructor_frame, width=30)
        self.instructor_age_entry.grid(row=1, column=1, padx=10, pady=5)
        
        ttk.Label(instructor_frame, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky='w')
        self.instructor_email_entry = ttk.Entry(instructor_frame, width=30)
        self.instructor_email_entry.grid(row=2, column=1, padx=10, pady=5)
        
        ttk.Label(instructor_frame, text="Instructor ID:").grid(row=3, column=0, padx=10, pady=5, sticky='w')
        self.instructor_id_entry = ttk.Entry(instructor_frame, width=30)
        self.instructor_id_entry.grid(row=3, column=1, padx=10, pady=5)
        
        ttk.Button(instructor_frame, text="Add Instructor", command=self.add_instructor).grid(row=4, column=0, columnspan=2, pady=20)
    
    def create_course_tab(self):
        # Course Form Tab
        course_frame = ttk.Frame(self.notebook)
        self.notebook.add(course_frame, text="Add Course")
        
        # Course form fields
        ttk.Label(course_frame, text="Course ID:").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        self.course_id_entry = ttk.Entry(course_frame, width=30)
        self.course_id_entry.grid(row=0, column=1, padx=10, pady=5)
        
        ttk.Label(course_frame, text="Course Name:").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        self.course_name_entry = ttk.Entry(course_frame, width=30)
        self.course_name_entry.grid(row=1, column=1, padx=10, pady=5)
        
        ttk.Label(course_frame, text="Instructor:").grid(row=2, column=0, padx=10, pady=5, sticky='w')
        self.course_instructor_combo = ttk.Combobox(course_frame, width=27, state='readonly')
        self.course_instructor_combo.grid(row=2, column=1, padx=10, pady=5)
        
        ttk.Button(course_frame, text="Add Course", command=self.add_course).grid(row=3, column=0, columnspan=2, pady=20)
        
        ttk.Button(course_frame, text="Refresh Instructors", command=self.refresh_instructor_combo).grid(row=4, column=0, columnspan=2, pady=10)
    
    def create_registration_tab(self):
        # Registration Tab
        registration_frame = ttk.Frame(self.notebook)
        self.notebook.add(registration_frame, text="Student Registration")
        
        # Student selection
        ttk.Label(registration_frame, text="Select Student:").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        self.registration_student_combo = ttk.Combobox(registration_frame, width=27, state='readonly')
        self.registration_student_combo.grid(row=0, column=1, padx=10, pady=5)
        
        # Course selection
        ttk.Label(registration_frame, text="Select Course:").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        self.registration_course_combo = ttk.Combobox(registration_frame, width=27, state='readonly')
        self.registration_course_combo.grid(row=1, column=1, padx=10, pady=5)
        
        ttk.Button(registration_frame, text="Register Student", command=self.register_student_to_course).grid(row=2, column=0, columnspan=2, pady=20)
        
        ttk.Button(registration_frame, text="Refresh Students", command=self.refresh_student_combo).grid(row=3, column=0, pady=10)
        ttk.Button(registration_frame, text="Refresh Courses", command=self.refresh_course_combo).grid(row=3, column=1, pady=10)
        
        # Instructor Assignment Section
        ttk.Separator(registration_frame, orient='horizontal').grid(row=4, column=0, columnspan=2, sticky='ew', pady=20)
        ttk.Label(registration_frame, text="Instructor Assignment", font=('Arial', 12, 'bold')).grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Label(registration_frame, text="Select Instructor:").grid(row=6, column=0, padx=10, pady=5, sticky='w')
        self.assignment_instructor_combo = ttk.Combobox(registration_frame, width=27, state='readonly')
        self.assignment_instructor_combo.grid(row=6, column=1, padx=10, pady=5)
        
        ttk.Label(registration_frame, text="Select Course:").grid(row=7, column=0, padx=10, pady=5, sticky='w')
        self.assignment_course_combo = ttk.Combobox(registration_frame, width=27, state='readonly')
        self.assignment_course_combo.grid(row=7, column=1, padx=10, pady=5)
        
        ttk.Button(registration_frame, text="Assign Instructor", command=self.assign_instructor_to_course).grid(row=8, column=0, columnspan=2, pady=20)
    
    def create_display_tab(self):
        # Display All Records Tab
        display_frame = ttk.Frame(self.notebook)
        self.notebook.add(display_frame, text="View Records")
        
        # Treeview for displaying records
        self.tree = ttk.Treeview(display_frame, columns=('Type', 'ID', 'Name', 'Details'), show='headings', height=20)
        self.tree.heading('Type', text='Type')
        self.tree.heading('ID', text='ID')
        self.tree.heading('Name', text='Name')
        self.tree.heading('Details', text='Details')
        
        self.tree.column('Type', width=100)
        self.tree.column('ID', width=150)
        self.tree.column('Name', width=200)
        self.tree.column('Details', width=400)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        buttons_frame = ttk.Frame(display_frame)
        buttons_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(buttons_frame, text="Refresh Display", command=self.refresh_display).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Edit Record", command=self.edit_record).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Delete Record", command=self.delete_record).pack(side=tk.LEFT, padx=5)
    
    def create_search_tab(self):
        # Search Functionality Tab
        search_frame = ttk.Frame(self.notebook)
        self.notebook.add(search_frame, text="Search")
        
        # Search controls
        search_controls = ttk.Frame(search_frame)
        search_controls.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(search_controls, text="Search by:").pack(side=tk.LEFT, padx=5)
        self.search_type = ttk.Combobox(search_controls, values=['Name', 'ID', 'Course'], state='readonly', width=10)
        self.search_type.pack(side=tk.LEFT, padx=5)
        self.search_type.set('Name')
        
        ttk.Label(search_controls, text="Search term:").pack(side=tk.LEFT, padx=5)
        self.search_entry = ttk.Entry(search_controls, width=20)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(search_controls, text="Search", command=self.search_records).pack(side=tk.LEFT, padx=5)
        ttk.Button(search_controls, text="Clear", command=self.clear_search).pack(side=tk.LEFT, padx=5)
        
        # Search results tree
        self.search_tree = ttk.Treeview(search_frame, columns=('Type', 'ID', 'Name', 'Details'), show='headings', height=18)
        self.search_tree.heading('Type', text='Type')
        self.search_tree.heading('ID', text='ID')
        self.search_tree.heading('Name', text='Name')
        self.search_tree.heading('Details', text='Details')
        
        self.search_tree.column('Type', width=100)
        self.search_tree.column('ID', width=150)
        self.search_tree.column('Name', width=200)
        self.search_tree.column('Details', width=400)
        
        self.search_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        
        file_menu.add_command(label="Backup Database", command=self.backup_database)
        file_menu.add_command(label="Restore Database", command=self.restore_database)
        file_menu.add_command(label="Export to JSON", command=self.export_to_json)
        file_menu.add_separator()
        file_menu.add_command(label="Export to CSV", command=self.export_to_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
    
    def add_student(self):
        try:
            name = self.student_name_entry.get().strip()
            age = int(self.student_age_entry.get())
            email = self.student_email_entry.get().strip()
            student_id = self.student_id_entry.get().strip()
            
            # Validate input
            if not name or not email or not student_id:
                raise ValueError("All fields are required!")
            
            if age < 0 or age > 100:
                raise ValueError("Age must be between 0 and 100!")
            
            # Add student to database
            result = self.db.add_student(student_id, name, age, email)
            if result is True:
                messagebox.showinfo("Success", f"Student {name} added successfully!")
                
                # Clear form
                self.student_name_entry.delete(0, tk.END)
                self.student_age_entry.delete(0, tk.END)
                self.student_email_entry.delete(0, tk.END)
                self.student_id_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Database Error", "Student ID or email already exists!")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def add_instructor(self):
        try:
            name = self.instructor_name_entry.get().strip()
            age = int(self.instructor_age_entry.get())
            email = self.instructor_email_entry.get().strip()
            instructor_id = self.instructor_id_entry.get().strip()
            
            # Validate input
            if not name or not email or not instructor_id:
                raise ValueError("All fields are required!")
            
            if age < 0 or age > 100:
                raise ValueError("Age must be between 0 and 100!")
            
            # Add instructor to database
            result = self.db.add_instructor(instructor_id, name, age, email)
            if result is True:
                messagebox.showinfo("Success", f"Instructor {name} added successfully!")
                
                # Clear form
                self.instructor_name_entry.delete(0, tk.END)
                self.instructor_age_entry.delete(0, tk.END)
                self.instructor_email_entry.delete(0, tk.END)
                self.instructor_id_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Database Error", "Instructor ID or email already exists!")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def add_course(self):
        try:
            course_id = self.course_id_entry.get().strip()
            course_name = self.course_name_entry.get().strip()
            instructor_selection = self.course_instructor_combo.get()
            
            # Validate input
            if not course_id or not course_name:
                raise ValueError("Course ID and Name are required!")
            
            instructor_id = None
            if instructor_selection:
                instructor_id = instructor_selection.split(" - ")[0]
            
            # Add course to database
            result = self.db.add_course(course_id, course_name, instructor_id)
            if result is True:
                messagebox.showinfo("Success", f"Course {course_name} added successfully!")
                
                # Clear form
                self.course_id_entry.delete(0, tk.END)
                self.course_name_entry.delete(0, tk.END)
                self.course_instructor_combo.set('')
            else:
                messagebox.showerror("Database Error", "Course ID already exists!")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def refresh_instructor_combo(self):
        instructors = self.db.get_all_instructors()
        instructor_list = [f"{instructor[0]} - {instructor[1]}" for instructor in instructors]
        self.course_instructor_combo['values'] = instructor_list
        self.assignment_instructor_combo['values'] = instructor_list
    
    def refresh_student_combo(self):
        students = self.db.get_all_students()
        student_list = [f"{student[0]} - {student[1]}" for student in students]
        self.registration_student_combo['values'] = student_list
    
    def refresh_course_combo(self):
        courses = self.db.get_all_courses()
        course_list = [f"{course[0]} - {course[1]}" for course in courses]
        self.registration_course_combo['values'] = course_list
        self.assignment_course_combo['values'] = course_list
    
    def register_student_to_course(self):
        student_selection = self.registration_student_combo.get()
        course_selection = self.registration_course_combo.get()
        
        if not student_selection or not course_selection:
            messagebox.showerror("Error", "Please select both student and course!")
            return
        
        student_id = student_selection.split(" - ")[0]
        course_id = course_selection.split(" - ")[0]
        
        # Register student to course in database
        success = self.db.register_student_to_course(student_id, course_id)
        if success:
            student_data = self.db.get_student(student_id)
            course_data = self.db.get_course(course_id)
            if student_data and course_data:
                messagebox.showinfo("Success", f"Student {student_data[1]} registered for {course_data[1]}!")
            else:
                messagebox.showinfo("Success", "Student registered for course successfully!")
        else:
            messagebox.showerror("Error", "Student is already registered for this course or registration failed!")
    
    def assign_instructor_to_course(self):
        instructor_selection = self.assignment_instructor_combo.get()
        course_selection = self.assignment_course_combo.get()
        
        if not instructor_selection or not course_selection:
            messagebox.showerror("Error", "Please select both instructor and course!")
            return
        
        instructor_id = instructor_selection.split(" - ")[0]
        course_id = course_selection.split(" - ")[0]
        
        # Get current course data to check if instructor already assigned
        course_data = self.db.get_course(course_id)
        if course_data and course_data[2]: 
            messagebox.showinfo("Info", f"Course already has an instructor assigned!")
            return
        
        # Update course with instructor
        course_name = course_data[1] if course_data else ""
        success = self.db.update_course(course_id, course_name, instructor_id)
        
        if success:
            instructor_data = self.db.get_instructor(instructor_id)
            if instructor_data and course_data:
                messagebox.showinfo("Success", f"Instructor {instructor_data[1]} assigned to {course_data[1]}!")
            else:
                messagebox.showinfo("Success", "Instructor assigned to course successfully!")
        else:
            messagebox.showerror("Error", "Failed to assign instructor to course!")
    
    def refresh_display(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add students from database
        students = self.db.get_all_students()
        for student in students:
            # Get student's courses
            student_courses = self.db.get_student_courses(student[0])
            courses = ", ".join([course[1] for course in student_courses])
            details = f"Age: {student[2]}, Email: {student[3]}, Courses: {courses}"
            self.tree.insert('', 'end', values=('Student', student[0], student[1], details))
        
        # Add instructors from database
        instructors = self.db.get_all_instructors()
        for instructor in instructors:
            # Get instructor's courses
            instructor_courses = self.db.get_instructor_courses(instructor[0])
            courses = ", ".join([course[1] for course in instructor_courses])
            details = f"Age: {instructor[2]}, Email: {instructor[3]}, Courses: {courses}"
            self.tree.insert('', 'end', values=('Instructor', instructor[0], instructor[1], details))
        
        # Add courses from database
        courses = self.db.get_all_courses()
        for course in courses:
            instructor_name = course[3] if course[3] else "No Instructor"
            # Get enrolled students
            course_students = self.db.get_course_students(course[0])
            students = ", ".join([student[1] for student in course_students])
            details = f"Instructor: {instructor_name}, Students: {students}"
            self.tree.insert('', 'end', values=('Course', course[0], course[1], details))
    
    def edit_record(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select a record to edit!")
            return
        
        messagebox.showinfo("Info", "Edit functionality can be implemented based on requirements!")
    
    def delete_record(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select a record to delete!")
            return
        
        item_values = self.tree.item(selected_item[0])['values']
        record_type = item_values[0]
        record_id = item_values[1]
        record_name = item_values[2]
        
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete {record_type}: {record_name}?"):
            success = False
            if record_type == 'Student':
                success = self.db.delete_student(record_id)
            elif record_type == 'Instructor':
                success = self.db.delete_instructor(record_id)
            elif record_type == 'Course':
                success = self.db.delete_course(record_id)
            
            if success:
                self.refresh_display()
                messagebox.showinfo("Success", f"{record_type} deleted successfully!")
            else:
                messagebox.showerror("Error", f"Failed to delete {record_type}!")
    
    def search_records(self):
        search_term = self.search_entry.get().lower()
        search_by = self.search_type.get()
        
        # Clear existing search results
        for item in self.search_tree.get_children():
            self.search_tree.delete(item)
        
        search_type_db = "name" if search_by == "Name" else "id"
        
        # Search students
        students = self.db.search_students(search_term, search_type_db)
        for student in students:
            student_courses = self.db.get_student_courses(student[0])
            courses = ", ".join([course[1] for course in student_courses])
            details = f"Age: {student[2]}, Email: {student[3]}, Courses: {courses}"
            self.search_tree.insert('', 'end', values=('Student', student[0], student[1], details))
        
        # Search instructors
        instructors = self.db.search_instructors(search_term, search_type_db)
        for instructor in instructors:
            instructor_courses = self.db.get_instructor_courses(instructor[0])
            courses = ", ".join([course[1] for course in instructor_courses])
            details = f"Age: {instructor[2]}, Email: {instructor[3]}, Courses: {courses}"
            self.search_tree.insert('', 'end', values=('Instructor', instructor[0], instructor[1], details))
        
        # Search courses
        courses = self.db.search_courses(search_term, search_type_db)
        for course in courses:
            instructor_name = course[3] if course[3] else "No Instructor"
            course_students = self.db.get_course_students(course[0])
            students = ", ".join([student[1] for student in course_students])
            details = f"Instructor: {instructor_name}, Students: {students}"
            self.search_tree.insert('', 'end', values=('Course', course[0], course[1], details))
    
    def clear_search(self):
        self.search_entry.delete(0, tk.END)
        for item in self.search_tree.get_children():
            self.search_tree.delete(item)
    
    def backup_database(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".db",
            filetypes=[("Database files", "*.db"), ("All files", "*.*")]
        )
        
        if filename:
            success, message = self.db.backup_database(filename)
            if success:
                messagebox.showinfo("Success", f"Database backed up successfully to: {filename}")
            else:
                messagebox.showerror("Error", f"Backup failed: {message}")
    
    def restore_database(self):
        filename = filedialog.askopenfilename(
            filetypes=[("Database files", "*.db"), ("All files", "*.*")]
        )
        
        if filename:
            if messagebox.askyesno("Confirm Restore", "This will replace all current data. Are you sure?"):
                success, message = self.db.restore_database(filename)
                if success:
                    messagebox.showinfo("Success", "Database restored successfully!")
                    self.refresh_display()  # Refresh display after restore
                else:
                    messagebox.showerror("Error", f"Restore failed: {message}")
    
    def export_to_json(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            success, message = self.db.export_to_json(filename)
            if success:
                messagebox.showinfo("Success", f"Data exported to JSON successfully: {filename}")
            else:
                messagebox.showerror("Error", f"Export failed: {message}")
    
    def export_to_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                import csv
                with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    
                    # Write header
                    writer.writerow(['Type', 'ID', 'Name', 'Age', 'Email', 'Additional Info'])
                    
                    # Write students
                    students = self.db.get_all_students()
                    for student in students:
                        courses = self.db.get_student_courses(student[0])
                        courses_str = ", ".join([course[1] for course in courses])
                        writer.writerow(['Student', student[0], student[1], 
                                       student[2], student[3], f"Courses: {courses_str}"])
                    
                    # Write instructors
                    instructors = self.db.get_all_instructors()
                    for instructor in instructors:
                        courses = self.db.get_instructor_courses(instructor[0])
                        courses_str = ", ".join([course[1] for course in courses])
                        writer.writerow(['Instructor', instructor[0], instructor[1],
                                       instructor[2], instructor[3], f"Courses: {courses_str}"])
                    
                    # Write courses
                    courses = self.db.get_all_courses()
                    for course in courses:
                        instructor_name = course[3] if course[3] else "No Instructor"
                        students = self.db.get_course_students(course[0])
                        students_str = ", ".join([student[1] for student in students])
                        writer.writerow(['Course', course[0], course[1],
                                       '', '', f"Instructor: {instructor_name}, Students: {students_str}"])
                
                messagebox.showinfo("Success", "Data exported to CSV successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export data: {str(e)}")
    

    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SchoolManagementGUI()
    app.run()
