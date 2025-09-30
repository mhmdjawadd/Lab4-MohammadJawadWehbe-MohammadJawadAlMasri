"""
Main entry point for the Student Management System.
Allows user to choose between Tkinter and PyQt5 interfaces.
"""

import sys
import tkinter as tk
from tkinter import messagebox


def show_menu():
    """Display menu to choose GUI."""
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("400x250")
    root.resizable(False, False)
    
    # Title
    title_label = tk.Label(root, text="Student Management System", 
                          font=("Arial", 16, "bold"), pady=20)
    title_label.pack()
    
    # Subtitle
    subtitle_label = tk.Label(root, text="Choose a GUI to launch:", 
                             font=("Arial", 12))
    subtitle_label.pack()
    
    # Button frame
    button_frame = tk.Frame(root, pady=20)
    button_frame.pack()
    
    def launch_tkinter():
        """Launch Tkinter GUI."""
        root.destroy()
        try:
            from tkinter_gui import main as tkinter_main
            tkinter_main()
        except Exception as e:
            print(f"Error launching Tkinter GUI: {e}")
            sys.exit(1)
    
    def launch_pyqt5():
        """Launch PyQt5 GUI."""
        root.destroy()
        try:
            from pyqt5_gui import main as pyqt5_main
            pyqt5_main()
        except Exception as e:
            print(f"Error launching PyQt5 GUI: {e}")
            sys.exit(1)
    
    # Tkinter button
    tkinter_btn = tk.Button(button_frame, text="Tkinter GUI\n(Student/Instructor/Course Management)", 
                           command=launch_tkinter, width=40, height=3,
                           font=("Arial", 10), bg="#4CAF50", fg="white")
    tkinter_btn.pack(pady=5)
    
    # PyQt5 button
    pyqt5_btn = tk.Button(button_frame, text="PyQt5 GUI\n(Course Registration)", 
                         command=launch_pyqt5, width=40, height=3,
                         font=("Arial", 10), bg="#2196F3", fg="white")
    pyqt5_btn.pack(pady=5)
    
    # Info label
    info_label = tk.Label(root, text="Both GUIs connect to the same database", 
                         font=("Arial", 9), fg="gray")
    info_label.pack(pady=10)
    
    root.mainloop()


def main():
    """Main entry point."""
    print("=" * 60)
    print("Student Management System")
    print("=" * 60)
    print()
    
    if len(sys.argv) > 1:
        gui_choice = sys.argv[1].lower()
        
        if gui_choice == "tkinter":
            print("Launching Tkinter GUI...")
            from tkinter_gui import main as tkinter_main
            tkinter_main()
        elif gui_choice == "pyqt5":
            print("Launching PyQt5 GUI...")
            from pyqt5_gui import main as pyqt5_main
            pyqt5_main()
        else:
            print(f"Unknown GUI choice: {gui_choice}")
            print("Usage: python main.py [tkinter|pyqt5]")
            print("Or run without arguments to see the menu")
    else:
        # Show menu if no arguments provided
        show_menu()


if __name__ == "__main__":
    main()
