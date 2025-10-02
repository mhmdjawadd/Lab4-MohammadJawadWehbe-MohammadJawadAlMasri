import json
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from typing import Dict, List, Any
from models import Student, Instructor, Course
from db import Database


class SchoolApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("School Management System")

        db_path = os.path.join(os.path.dirname(__file__), "school.db")
        self.db = Database(db_path)
        self.db.create_tables()

        self._build_ui()
        self.refresh_all_views()

    def _build_ui(self):
        self._build_menu()

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self.tab_manage = ttk.Frame(notebook)
        self.tab_relations = ttk.Frame(notebook)
        self.tab_records = ttk.Frame(notebook)

        notebook.add(self.tab_manage, text="Add Records")
        notebook.add(self.tab_relations, text="Register / Assign")
        notebook.add(self.tab_records, text="Records & Search")

        self._build_tab_manage()
        self._build_tab_relations()
        self._build_tab_records()

    def _build_menu(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Save", command=self.on_save)
        file_menu.add_command(label="Load", command=self.on_load)
        file_menu.add_command(label="Reload DB", command=self.refresh_all_views)
        file_menu.add_command(label="Backup DB", command=self._on_backup_db)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menubar)

    def _build_tab_manage(self):
        wrapper = ttk.Frame(self.tab_manage)
        wrapper.pack(fill=tk.BOTH, expand=True)

        # 3 columns: Student, Instructor, Course
        student_fr = ttk.LabelFrame(wrapper, text="Add Student")
        instructor_fr = ttk.LabelFrame(wrapper, text="Add Instructor")
        course_fr = ttk.LabelFrame(wrapper, text="Add Course")

        student_fr.grid(row=0, column=0, sticky="nsew", padx=6, pady=6)
        instructor_fr.grid(row=0, column=1, sticky="nsew", padx=6, pady=6)
        course_fr.grid(row=0, column=2, sticky="nsew", padx=6, pady=6)

        for i in range(3):
            wrapper.columnconfigure(i, weight=1)
        wrapper.rowconfigure(0, weight=1)

        # Student 
        self.s_name = tk.StringVar()
        self.s_age = tk.StringVar()
        self.s_email = tk.StringVar()
        self.s_id = tk.StringVar()

        self._labeled_entry(student_fr, "Name", self.s_name, 0)
        self._labeled_entry(student_fr, "Age", self.s_age, 1)
        self._labeled_entry(student_fr, "Email", self.s_email, 2)

        self._labeled_entry(student_fr, "Student ID", self.s_id, 3)
        ttk.Button(student_fr, text="Add Student", command=self.on_add_student).grid(row=4, column=0, columnspan=2, pady=(8,0), sticky="ew")

        # Instructor 
        self.i_name = tk.StringVar()
        self.i_age = tk.StringVar()
        self.i_email = tk.StringVar()
        self.i_id = tk.StringVar()

        self._labeled_entry(instructor_fr, "Name", self.i_name, 0)
        self._labeled_entry(instructor_fr, "Age", self.i_age, 1)

        self._labeled_entry(instructor_fr, "Email", self.i_email, 2)
        self._labeled_entry(instructor_fr, "Instructor ID", self.i_id, 3)

        ttk.Button(instructor_fr, text="Add Instructor", command=self.on_add_instructor).grid(row=4, column=0, columnspan=2, pady=(8,0), sticky="ew")

        # Course form
        self.c_name = tk.StringVar()
        self.c_id = tk.StringVar()

        self.c_instructor = tk.StringVar()

        self._labeled_entry(course_fr, "Course Name", self.c_name, 0)
        self._labeled_entry(course_fr, "Course ID", self.c_id, 1)

        ttk.Label(course_fr, text="Instructor").grid(row=2, column=0, sticky="w", pady=2)
        self.c_instructor_cb = ttk.Combobox(course_fr, textvariable=self.c_instructor, state="readonly")
        self.c_instructor_cb.grid(row=2, column=1, sticky="ew", pady=2)


        ttk.Button(course_fr, text="Add Course", command=self.on_add_course).grid(row=3, column=0, columnspan=2, pady=(8,0), sticky="ew")

        for fr in (student_fr, instructor_fr, course_fr):
            for c in range(2):
                fr.columnconfigure(c, weight=1)

        self._refresh_instructor_combo()

    def _build_tab_relations(self):
        wrapper = ttk.Frame(self.tab_relations)
        wrapper.pack(fill=tk.BOTH, expand=True)

        # Student -> Course registration
        reg_fr = ttk.LabelFrame(wrapper, text="Register Student to Course")
        reg_fr.grid(row=0, column=0, sticky="nsew", padx=6, pady=6)

        self.sel_student = tk.StringVar()
        self.sel_course_for_student = tk.StringVar()

        ttk.Label(reg_fr, text="Student").grid(row=0, column=0, sticky="w", pady=2)
        self.sel_student_cb = ttk.Combobox(reg_fr, textvariable=self.sel_student, state="readonly")
        self.sel_student_cb.grid(row=0, column=1, sticky="ew", pady=2)


        ttk.Label(reg_fr, text="Course").grid(row=1, column=0, sticky="w", pady=2)
        self.sel_course_for_student_cb = ttk.Combobox(reg_fr, textvariable=self.sel_course_for_student, state="readonly")
        self.sel_course_for_student_cb.grid(row=1, column=1, sticky="ew", pady=2)

        ttk.Button(reg_fr, text="Register", command=self.on_register_student).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(6,0))
        reg_fr.columnconfigure(1, weight=1)

        # Assign Instructor -> Course (change/assign)
        assign_fr = ttk.LabelFrame(wrapper, text="Assign Instructor to Course")
        assign_fr.grid(row=0, column=1, sticky="nsew", padx=6, pady=6)


        self.sel_instructor = tk.StringVar()
        self.sel_course_for_instructor = tk.StringVar()

        ttk.Label(assign_fr, text="Course").grid(row=0, column=0, sticky="w", pady=2)
        self.sel_course_for_instructor_cb = ttk.Combobox(assign_fr, textvariable=self.sel_course_for_instructor, state="readonly")
        self.sel_course_for_instructor_cb.grid(row=0, column=1, sticky="ew", pady=2)


        ttk.Label(assign_fr, text="Instructor").grid(row=1, column=0, sticky="w", pady=2)
        self.sel_instructor_cb = ttk.Combobox(assign_fr, textvariable=self.sel_instructor, state="readonly")
        self.sel_instructor_cb.grid(row=1, column=1, sticky="ew", pady=2)


        ttk.Button(assign_fr, text="Assign", command=self.on_assign_instructor).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(6,0))
        assign_fr.columnconfigure(1, weight=1)

        wrapper.columnconfigure(0, weight=1)
        wrapper.columnconfigure(1, weight=1)
        
        wrapper.rowconfigure(0, weight=1)

        self._refresh_student_combo()
        self._refresh_course_combos()
        self._refresh_instructor_combo()

    def _build_tab_records(self):
        top = ttk.Frame(self.tab_records)
        top.pack(fill=tk.X, padx=6, pady=6)

        ttk.Label(top, text="Search").pack(side=tk.LEFT)
        self.search_q = tk.StringVar()
        search_entry = ttk.Entry(top, textvariable=self.search_q, width=40)
        search_entry.pack(side=tk.LEFT, padx=(6,6))
        ttk.Button(top, text="Find", command=self.refresh_all_views).pack(side=tk.LEFT)
        ttk.Button(top, text="Clear", command=self._clear_search).pack(side=tk.LEFT, padx=(6,0))

        body = ttk.Frame(self.tab_records)
        body.pack(fill=tk.BOTH, expand=True, padx=6, pady=(0,6))

        # Students Tree
        stu_frame = ttk.LabelFrame(body, text="Students")
        stu_frame.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)
        cols_s = ("student_id", "name", "age", "email", "courses")
        self.tree_students = ttk.Treeview(stu_frame, columns=cols_s, show="headings", height=8)
        for c, h in zip(cols_s, ("ID", "Name", "Age", "Email", "Courses")):
            self.tree_students.heading(c, text=h)
            self.tree_students.column(c, width=100, anchor=tk.W)
        self.tree_students.pack(fill=tk.BOTH, expand=True)
        btns_s = ttk.Frame(stu_frame)
        btns_s.pack(fill=tk.X)
        ttk.Button(btns_s, text="Edit Selected", command=lambda: self.on_edit("student")).pack(side=tk.LEFT)
        ttk.Button(btns_s, text="Delete Selected", command=lambda: self.on_delete("student")).pack(side=tk.LEFT, padx=(6,0))

        # Instructors Tree
        ins_frame = ttk.LabelFrame(body, text="Instructors")
        ins_frame.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)
        cols_i = ("instructor_id", "name", "age", "email", "courses")
        self.tree_instructors = ttk.Treeview(ins_frame, columns=cols_i, show="headings", height=8)
        for c, h in zip(cols_i, ("ID", "Name", "Age", "Email", "Courses")):
            self.tree_instructors.heading(c, text=h)
            self.tree_instructors.column(c, width=100, anchor=tk.W)
        self.tree_instructors.pack(fill=tk.BOTH, expand=True)
        btns_i = ttk.Frame(ins_frame)
        btns_i.pack(fill=tk.X)
        ttk.Button(btns_i, text="Edit Selected", command=lambda: self.on_edit("instructor")).pack(side=tk.LEFT)
        ttk.Button(btns_i, text="Delete Selected", command=lambda: self.on_delete("instructor")).pack(side=tk.LEFT, padx=(6,0))

        # Courses Tree
        c_frame = ttk.LabelFrame(body, text="Courses")
        c_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=4, pady=4)
        cols_c = ("course_id", "name", "instructor", "enrolled")
        self.tree_courses = ttk.Treeview(c_frame, columns=cols_c, show="headings", height=10)
        for c, h in zip(cols_c, ("ID", "Name", "Instructor", "Enrolled")):
            self.tree_courses.heading(c, text=h)
            self.tree_courses.column(c, width=120, anchor=tk.W)
        self.tree_courses.pack(fill=tk.BOTH, expand=True)
        btns_c = ttk.Frame(c_frame)
        btns_c.pack(fill=tk.X)
        ttk.Button(btns_c, text="Edit Selected", command=lambda: self.on_edit("course")).pack(side=tk.LEFT)
        ttk.Button(btns_c, text="Delete Selected", command=lambda: self.on_delete("course")).pack(side=tk.LEFT, padx=(6,0))

        # Save/Load quick buttons
        bottom = ttk.Frame(self.tab_records)
        bottom.pack(fill=tk.X, padx=6, pady=(0,6))
        ttk.Button(bottom, text="Save", command=self.on_save).pack(side=tk.LEFT)
        ttk.Button(bottom, text="Load", command=self.on_load).pack(side=tk.LEFT, padx=(6,0))
        ttk.Button(bottom, text="Backup DB", command=self._on_backup_db).pack(side=tk.LEFT, padx=(6,0))
        ttk.Button(bottom, text="Export to CSV", command=self.on_export_csv).pack(side=tk.LEFT, padx=(6,0))

        for r in range(2):
            body.rowconfigure(r, weight=1)
        for c in range(2):
            body.columnconfigure(c, weight=1)

        self.refresh_all_views()

    def _labeled_entry(self, parent, text, var, row):
        ttk.Label(parent, text=text).grid(row=row, column=0, sticky="w", pady=2)
        ent = ttk.Entry(parent, textvariable=var)
        ent.grid(row=row, column=1, sticky="ew", pady=2)
        return ent

    def _refresh_instructor_combo(self):
        instructors = self.db.list_instructors()
        items = [f"{ins['instructor_id']} - {ins['name']}" for ins in instructors]
        self.c_instructor_cb["values"] = items
        # Also update the instructor dropdown in the relations tab if it exists
        if hasattr(self, 'sel_instructor_cb'):
            self.sel_instructor_cb["values"] = items
        
    def _refresh_student_combo(self):
        students = self.db.list_students()
        items = [f"{s['student_id']} - {s['name']}" for s in students]
        self.sel_student_cb["values"] = items

    def _refresh_course_combos(self):
        courses = self.db.list_courses()
        items = [f"{c['course_id']} - {c['course_name']}" for c in courses]
        self.sel_course_for_student_cb["values"] = items
        self.sel_course_for_instructor_cb["values"] = items

    def _parse_combo_id(self, value: str) -> str:
        # Expect format "<id> - <name>"
        return value.split(" - ")[0] if value else ""

    def _clear_search(self):
        self.search_q.set("")
        self.refresh_all_views()

    def _on_backup_db(self):
        path = filedialog.asksaveasfilename(defaultextension=".db", filetypes=[("SQLite DB", "*.db"), ("All Files", "*.*")])
        if not path:
            return
        try:
            self.db.backup(path)
            messagebox.showinfo("Backup", "Database backup created.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _matches_search(self, *fields) -> bool:
        q = self.search_q.get().strip().lower()
        if not q:
            return True
        for f in fields:
            if f is None:
                continue
            if q in str(f).lower():
                return True
        return False

    # ---------- Actions: Add ----------
    def on_add_student(self):
        try:
            name = self.s_name.get().strip()
            age = int(self.s_age.get().strip())
            email = self.s_email.get().strip()
            sid = self.s_id.get().strip()
            if not sid:
                raise ValueError("Student ID is required.")
            
            # Validate using model
            stu = Student(name, age, email, sid)
            
            # Add to database
            self.db.add_student(sid, stu.name, stu.age, stu._email)
            
            # Clear form
            self.s_name.set("")
            self.s_age.set("")
            self.s_email.set("")
            self.s_id.set("")
            
            # Refresh UI
            self._refresh_student_combo()
            self.refresh_all_views()
            messagebox.showinfo("Success", "Student added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_add_instructor(self):
        try:
            name = self.i_name.get().strip()
            age = int(self.i_age.get().strip())
            email = self.i_email.get().strip()
            iid = self.i_id.get().strip()
            if not iid:
                raise ValueError("Instructor ID is required.")
            
            # Validate using model
            inst = Instructor(name, age, email, iid)
            
            # Add to database
            self.db.add_instructor(iid, inst.name, inst.age, inst._email)
            
            # Clear form
            self.i_name.set("")
            self.i_age.set("")
            self.i_email.set("")
            self.i_id.set("")
            
            # Refresh UI
            self._refresh_instructor_combo()
            self.refresh_all_views()
            messagebox.showinfo("Success", "Instructor added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_add_course(self):
        try:
            name = self.c_name.get().strip()
            cid = self.c_id.get().strip()
            instructor_val = self.c_instructor.get()
            iid = self._parse_combo_id(instructor_val)
            if not cid:
                raise ValueError("Course ID is required.")
            if not iid:
                raise ValueError("Select a valid instructor.")
            
            # Add to database
            self.db.add_course(cid, name, iid)
            
            # Clear form
            self.c_name.set("")
            self.c_id.set("")
            self.c_instructor.set("")
            
            # Refresh UI
            self._refresh_course_combos()
            self.refresh_all_views()
            messagebox.showinfo("Success", "Course added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Actions: Relations ----------
    def on_register_student(self):
        try:
            sid = self._parse_combo_id(self.sel_student.get())
            cid = self._parse_combo_id(self.sel_course_for_student.get())
            if not sid:
                raise ValueError("Select a valid student.")
            if not cid:
                raise ValueError("Select a valid course.")
            
            # Register in database
            self.db.register_student(sid, cid)
            
            # Refresh UI
            self.refresh_all_views()
            messagebox.showinfo("Success", "Student registered to course.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_assign_instructor(self):
        try:
            cid = self._parse_combo_id(self.sel_course_for_instructor.get())
            iid = self._parse_combo_id(self.sel_instructor.get())
            if not cid:
                raise ValueError("Select a valid course.")
            if not iid:
                raise ValueError("Select a valid instructor.")
            
            # Assign in database
            self.db.assign_instructor(cid, iid)
            
            # Refresh UI
            self.refresh_all_views()
            messagebox.showinfo("Success", "Instructor assigned to course.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Records / Views ----------
    def refresh_all_views(self):
        self._refresh_students_view()
        self._refresh_instructors_view()
        self._refresh_courses_view()
        self._refresh_student_combo()
        self._refresh_course_combos()
        self._refresh_instructor_combo()

    def _refresh_students_view(self):
        self.tree_students.delete(*self.tree_students.get_children())
        students = self.db.list_students()
        for s in students:
            if not self._matches_search(s['student_id'], s['name'], s['email'], s.get('registered_courses', '')):
                continue
            courses = s.get('registered_courses', '') or ''
            self.tree_students.insert("", tk.END, iid=s['student_id'], 
                                     values=(s['student_id'], s['name'], s['age'], s['email'], courses))

    def _refresh_instructors_view(self):
        self.tree_instructors.delete(*self.tree_instructors.get_children())
        instructors = self.db.list_instructors()
        for ins in instructors:
            if not self._matches_search(ins['instructor_id'], ins['name'], ins['email'], ins.get('assigned_courses', '')):
                continue
            courses = ins.get('assigned_courses', '') or ''
            self.tree_instructors.insert("", tk.END, iid=ins['instructor_id'], 
                                        values=(ins['instructor_id'], ins['name'], ins['age'], ins['email'], courses))

    def _refresh_courses_view(self):
        self.tree_courses.delete(*self.tree_courses.get_children())
        courses = self.db.list_courses()
        for c in courses:
            inst_text = f"{c['instructor_id']} - {c['instructor_name']}" if c['instructor_id'] else ""
            enrolled = len(c.get('enrolled_student_ids', '').split(',')) if c.get('enrolled_student_ids') else 0
            if not self._matches_search(c['course_id'], c['course_name'], inst_text, enrolled):
                continue
            self.tree_courses.insert("", tk.END, iid=c['course_id'], 
                                    values=(c['course_id'], c['course_name'], inst_text, enrolled))

    # ---------- Edit/Delete ----------
    def on_delete(self, kind: str):
        try:
            if kind == "student":
                selection = self.tree_students.selection()
                if not selection:
                    raise ValueError("Select a student.")
                sid = selection[0]
                self.db.delete_student(sid)
            elif kind == "instructor":
                selection = self.tree_instructors.selection()
                if not selection:
                    raise ValueError("Select an instructor.")
                iid = selection[0]
                # Check if instructor is assigned to any course
                courses = self.db.list_courses()
                for c in courses:
                    if c.get('instructor_id') == iid:
                        raise ValueError("Can't delete instructor assigned to courses. Reassign first.")
                self.db.delete_instructor(iid)
            elif kind == "course":
                selection = self.tree_courses.selection()
                if not selection:
                    raise ValueError("Select a course.")
                cid = selection[0]
                self.db.delete_course(cid)
            else:
                return
            self.refresh_all_views()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_edit(self, kind: str):
        try:
            if kind == "student":
                selection = self.tree_students.selection()
                if not selection:
                    raise ValueError("Select a student.")
                sid = selection[0]
                student = self.db.get_student(sid)
                if not student:
                    raise ValueError("Student not found.")
                self._open_edit_student(student)
            elif kind == "instructor":
                selection = self.tree_instructors.selection()
                if not selection:
                    raise ValueError("Select an instructor.")
                iid = selection[0]
                instructor = self.db.get_instructor(iid)
                if not instructor:
                    raise ValueError("Instructor not found.")
                self._open_edit_instructor(instructor)
            elif kind == "course":
                selection = self.tree_courses.selection()
                if not selection:
                    raise ValueError("Select a course.")
                cid = selection[0]
                course = self.db.get_course(cid)
                if not course:
                    raise ValueError("Course not found.")
                self._open_edit_course(course)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _open_edit_student(self, student: Dict[str, Any]):
        win = tk.Toplevel(self.root)
        win.title(f"Edit Student: {student['student_id']}")
        name_v = tk.StringVar(value=student['name'])
        age_v = tk.StringVar(value=str(student['age']))
        email_v = tk.StringVar(value=student['email'])
        self._labeled_entry(win, "Name", name_v, 0)
        self._labeled_entry(win, "Age", age_v, 1)
        self._labeled_entry(win, "Email", email_v, 2)
        def save():
            try:
                # Validate using model
                tmp = Student(name_v.get().strip(), int(age_v.get().strip()), 
                             email_v.get().strip(), student['student_id'])
                
                # Update in database
                self.db.update_student(student['student_id'], tmp.name, tmp.age, tmp._email)
                self.refresh_all_views()
                win.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))
        ttk.Button(win, text="Save", command=save).grid(row=3, column=0, columnspan=2, sticky="ew", pady=6)
        for c in range(2):
            win.columnconfigure(c, weight=1)

    def _open_edit_instructor(self, instructor: Dict[str, Any]):
        win = tk.Toplevel(self.root)
        win.title(f"Edit Instructor: {instructor['instructor_id']}")
        name_v = tk.StringVar(value=instructor['name'])
        age_v = tk.StringVar(value=str(instructor['age']))
        email_v = tk.StringVar(value=instructor['email'])
        self._labeled_entry(win, "Name", name_v, 0)
        self._labeled_entry(win, "Age", age_v, 1)
        self._labeled_entry(win, "Email", email_v, 2)
        def save():
            try:
                # Validate using model
                tmp = Instructor(name_v.get().strip(), int(age_v.get().strip()), 
                                email_v.get().strip(), instructor['instructor_id'])
                
                # Update in database
                self.db.update_instructor(instructor['instructor_id'], tmp.name, tmp.age, tmp._email)
                self.refresh_all_views()
                win.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))
        ttk.Button(win, text="Save", command=save).grid(row=3, column=0, columnspan=2, sticky="ew", pady=6)
        for c in range(2):
            win.columnconfigure(c, weight=1)

    def _open_edit_course(self, course: Dict[str, Any]):
        win = tk.Toplevel(self.root)
        win.title(f"Edit Course: {course['course_id']}")
        name_v = tk.StringVar(value=course['course_name'])
        id_v = tk.StringVar(value=course['course_id'])
        self._labeled_entry(win, "Course Name", name_v, 0)
        # ID is not editable to keep references stable
        self._labeled_entry(win, "Course ID (read-only)", id_v, 1)
        id_entry = win.grid_slaves(row=1, column=1)[0]
        id_entry.configure(state="readonly")
        
        ttk.Label(win, text="Instructor").grid(row=2, column=0, sticky="w", pady=2)
        inst_v = tk.StringVar()
        inst_cb = ttk.Combobox(win, textvariable=inst_v, state="readonly")
        instructors = self.db.list_instructors()
        items = [f"{ins['instructor_id']} - {ins['name']}" for ins in instructors]
        inst_cb["values"] = items
        # Set current instructor
        if course.get('instructor_id'):
            current = f"{course['instructor_id']} - {course.get('instructor_name', '')}"
            inst_cb.set(current)
        inst_cb.grid(row=2, column=1, sticky="ew", pady=2)
        
        def save():
            try:
                new_iid = self._parse_combo_id(inst_v.get())
                
                # Update in database
                self.db.update_course(course['course_id'], name=name_v.get().strip(), instructor_id=new_iid)
                self.refresh_all_views()
                win.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))
        ttk.Button(win, text="Save", command=save).grid(row=3, column=0, columnspan=2, sticky="ew", pady=6)
        for col in range(2):
            win.columnconfigure(col, weight=1)

    # ---------- Save / Load ----------
    def on_save(self):
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")])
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
            messagebox.showinfo("Saved", "Data saved successfully.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_load(self):
        path = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")])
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
            messagebox.showinfo("Loaded", "Data loaded successfully.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def on_export_csv(self):
        """Export records to CSV files."""
        try:
            directory = filedialog.askdirectory(title="Select Directory to Save CSV Files")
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
                    
            messagebox.showinfo("Export Complete", f"Data exported to CSV files in {directory}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data: {str(e)}")


def main():
    root = tk.Tk()
    app = SchoolApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()