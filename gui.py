import tkinter as tk
from tkinter import ttk, messagebox
from extensions import db
from app import create_app
from models import Student, Teacher, Class, Enrollment, Grade, Attendance
import datetime

# Initialize Flask app & DB context
app = create_app()
app.app_context().push()

class SchoolGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("School Management System")
        self.root.geometry("950x650")

        # -------------------
        # Apply Styles
        # -------------------
        style = ttk.Style()
        style.theme_use("clam")  # try: "alt", "default", "vista", "xpnative"

        style.configure("Treeview",
                        background="#f5f5f5",
                        foreground="black",
                        rowheight=25,
                        fieldbackground="#f5f5f5")
        style.map("Treeview",
                  background=[("selected", "#4a90e2")],
                  foreground=[("selected", "white")])

        style.configure("TNotebook.Tab",
                        padding=[15, 5],
                        font=("Arial", 11, "bold"))

        style.configure("TButton",
                        background="#4a90e2",
                        foreground="white",
                        font=("Arial", 10, "bold"))
        style.map("TButton",
                  background=[("active", "#357ABD")])

        title = tk.Label(root, text="📘 School Management Dashboard",
                         font=("Arial", 16, "bold"), bg="#4a90e2", fg="white", pady=10)
        title.pack(fill="x")

        self.tabControl = ttk.Notebook(root)

        # Tabs
        self.student_tab = ttk.Frame(self.tabControl)
        self.teacher_tab = ttk.Frame(self.tabControl)
        self.class_tab = ttk.Frame(self.tabControl)
        self.enrollment_tab = ttk.Frame(self.tabControl)
        self.grade_tab = ttk.Frame(self.tabControl)
        self.attendance_tab = ttk.Frame(self.tabControl)

        self.tabControl.add(self.student_tab, text="Students")
        self.tabControl.add(self.teacher_tab, text="Teachers")
        self.tabControl.add(self.class_tab, text="Classes")
        self.tabControl.add(self.enrollment_tab, text="Enrollments")
        self.tabControl.add(self.grade_tab, text="Grades")
        self.tabControl.add(self.attendance_tab, text="Attendance")

        self.tabControl.pack(expand=1, fill="both")

        # Setup Tabs
        self.setup_students_tab()
        self.setup_teachers_tab()
        self.setup_classes_tab()
        self.setup_enrollments_tab()
        self.setup_grades_tab()
        self.setup_attendance_tab()

    # ---------------- Students ----------------
    def setup_students_tab(self):
        frame = ttk.LabelFrame(self.student_tab, text="Add Student")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Age").grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame, text="Grade").grid(row=0, column=2, padx=5, pady=5)

        self.student_name = tk.Entry(frame)
        self.student_age = tk.Entry(frame)
        self.student_grade = tk.Entry(frame)

        self.student_name.grid(row=1, column=0, padx=5)
        self.student_age.grid(row=1, column=1, padx=5)
        self.student_grade.grid(row=1, column=2, padx=5)

        ttk.Button(frame, text="Add Student", command=self.add_student).grid(row=1, column=3, padx=5)

        self.student_tree = ttk.Treeview(self.student_tab,
                                         columns=("ID", "Name", "Age", "Grade"), show='headings')
        for col in ("ID","Name","Age","Grade"):
            self.student_tree.heading(col, text=col)
            self.student_tree.column(col, anchor="center")
        self.student_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_students()

    def add_student(self):
        try:
            student = Student(
                name=self.student_name.get(),
                age=int(self.student_age.get()),
                grade=self.student_grade.get()
            )
            db.session.add(student)
            db.session.commit()
            self.load_students()
            messagebox.showinfo("Success", "✅ Student added successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_students(self):
        for row in self.student_tree.get_children():
            self.student_tree.delete(row)
        for s in Student.query.all():
            self.student_tree.insert("", "end", values=(s.id, s.name, s.age, s.grade))

    # ---------------- Teachers ----------------
    def setup_teachers_tab(self):
        frame = ttk.LabelFrame(self.teacher_tab, text="Add Teacher")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Subject").grid(row=0, column=1, padx=5, pady=5)

        self.teacher_name = tk.Entry(frame)
        self.teacher_subject = tk.Entry(frame)

        self.teacher_name.grid(row=1, column=0, padx=5)
        self.teacher_subject.grid(row=1, column=1, padx=5)

        ttk.Button(frame, text="Add Teacher", command=self.add_teacher).grid(row=1, column=2, padx=5)

        self.teacher_tree = ttk.Treeview(self.teacher_tab,
                                         columns=("ID", "Name", "Subject"), show='headings')
        for col in ("ID","Name","Subject"):
            self.teacher_tree.heading(col, text=col)
            self.teacher_tree.column(col, anchor="center")
        self.teacher_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_teachers()

    def add_teacher(self):
        try:
            teacher = Teacher(name=self.teacher_name.get(), subject=self.teacher_subject.get())
            db.session.add(teacher)
            db.session.commit()
            self.load_teachers()
            messagebox.showinfo("Success", "✅ Teacher added successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_teachers(self):
        for row in self.teacher_tree.get_children():
            self.teacher_tree.delete(row)
        for t in Teacher.query.all():
            self.teacher_tree.insert("", "end", values=(t.id, t.name, t.subject))

    # ---------------- Classes ----------------
    def setup_classes_tab(self):
        frame = ttk.LabelFrame(self.class_tab, text="Add Class")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Class Name").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Teacher ID").grid(row=0, column=1, padx=5, pady=5)

        self.class_name = tk.Entry(frame)
        self.class_teacher = tk.Entry(frame)

        self.class_name.grid(row=1, column=0, padx=5)
        self.class_teacher.grid(row=1, column=1, padx=5)

        ttk.Button(frame, text="Add Class", command=self.add_class).grid(row=1, column=2, padx=5)

        self.class_tree = ttk.Treeview(self.class_tab,
                                       columns=("ID", "Name", "Teacher ID"), show='headings')
        for col in ("ID","Name","Teacher ID"):
            self.class_tree.heading(col, text=col)
            self.class_tree.column(col, anchor="center")
        self.class_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_classes()

    def add_class(self):
        try:
            class_ = Class(name=self.class_name.get(), teacher_id=int(self.class_teacher.get()))
            db.session.add(class_)
            db.session.commit()
            self.load_classes()
            messagebox.showinfo("Success", "✅ Class added successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_classes(self):
        for row in self.class_tree.get_children():
            self.class_tree.delete(row)
        for c in Class.query.all():
            self.class_tree.insert("", "end", values=(c.id, c.name, c.teacher_id))

    # ---------------- Enrollments ----------------
    def setup_enrollments_tab(self):
        frame = ttk.LabelFrame(self.enrollment_tab, text="Enroll Student")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Student ID").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Class ID").grid(row=0, column=1, padx=5, pady=5)

        self.enroll_student = tk.Entry(frame)
        self.enroll_class = tk.Entry(frame)

        self.enroll_student.grid(row=1, column=0, padx=5)
        self.enroll_class.grid(row=1, column=1, padx=5)

        ttk.Button(frame, text="Enroll", command=self.add_enrollment).grid(row=1, column=2, padx=5)

        self.enroll_tree = ttk.Treeview(self.enrollment_tab,
                                        columns=("ID", "Student ID", "Class ID"), show='headings')
        for col in ("ID","Student ID","Class ID"):
            self.enroll_tree.heading(col, text=col)
            self.enroll_tree.column(col, anchor="center")
        self.enroll_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_enrollments()

    def add_enrollment(self):
        try:
            enrollment = Enrollment(student_id=int(self.enroll_student.get()), class_id=int(self.enroll_class.get()))
            db.session.add(enrollment)
            db.session.commit()
            self.load_enrollments()
            messagebox.showinfo("Success", "✅ Student enrolled successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_enrollments(self):
        for row in self.enroll_tree.get_children():
            self.enroll_tree.delete(row)
        for e in Enrollment.query.all():
            self.enroll_tree.insert("", "end", values=(e.id, e.student_id, e.class_id))

    # ---------------- Grades ----------------
    def setup_grades_tab(self):
        frame = ttk.LabelFrame(self.grade_tab, text="Add Grade")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Student ID").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Class ID").grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame, text="Grade").grid(row=0, column=2, padx=5, pady=5)

        self.grade_student = tk.Entry(frame)
        self.grade_class = tk.Entry(frame)
        self.grade_value = tk.Entry(frame)

        self.grade_student.grid(row=1, column=0, padx=5)
        self.grade_class.grid(row=1, column=1, padx=5)
        self.grade_value.grid(row=1, column=2, padx=5)

        ttk.Button(frame, text="Save Grade", command=self.add_grade).grid(row=1, column=3, padx=5)

        self.grade_tree = ttk.Treeview(self.grade_tab,
                                       columns=("ID", "Student ID", "Class ID", "Grade"), show='headings')
        for col in ("ID","Student ID","Class ID","Grade"):
            self.grade_tree.heading(col, text=col)
            self.grade_tree.column(col, anchor="center")
        self.grade_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_grades()

    def add_grade(self):
        try:
            grade = Grade(student_id=int(self.grade_student.get()), class_id=int(self.grade_class.get()), grade=self.grade_value.get())
            db.session.add(grade)
            db.session.commit()
            self.load_grades()
            messagebox.showinfo("Success", "✅ Grade saved successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_grades(self):
        for row in self.grade_tree.get_children():
            self.grade_tree.delete(row)
        for g in Grade.query.all():
            self.grade_tree.insert("", "end", values=(g.id, g.student_id, g.class_id, g.grade))

    # ---------------- Attendance ----------------
    def setup_attendance_tab(self):
        frame = ttk.LabelFrame(self.attendance_tab, text="Record Attendance")
        frame.pack(fill="x", pady=10, padx=10)

        tk.Label(frame, text="Student ID").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(frame, text="Class ID").grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame, text="Date (YYYY-MM-DD)").grid(row=0, column=2, padx=5, pady=5)
        tk.Label(frame, text="Status").grid(row=0, column=3, padx=5, pady=5)

        self.attend_student = tk.Entry(frame)
        self.attend_class = tk.Entry(frame)
        self.attend_date = tk.Entry(frame)
        self.attend_status = tk.Entry(frame)

        self.attend_student.grid(row=1, column=0, padx=5)
        self.attend_class.grid(row=1, column=1, padx=5)
        self.attend_date.grid(row=1, column=2, padx=5)
        self.attend_status.grid(row=1, column=3, padx=5)

        ttk.Button(frame, text="Save Attendance", command=self.add_attendance).grid(row=1, column=4, padx=5)

        self.attend_tree = ttk.Treeview(self.attendance_tab,
                                        columns=("ID", "Student ID", "Class ID", "Date", "Status"), show='headings')
        for col in ("ID","Student ID","Class ID","Date","Status"):
            self.attend_tree.heading(col, text=col)
            self.attend_tree.column(col, anchor="center")
        self.attend_tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.load_attendance()

    def add_attendance(self):
        try:
            date_val = datetime.datetime.strptime(self.attend_date.get(), "%Y-%m-%d").date()
            attendance = Attendance(
                student_id=int(self.attend_student.get()),
                class_id=int(self.attend_class.get()),
                date=date_val,
                status=self.attend_status.get()
            )
            db.session.add(attendance)
            db.session.commit()
            self.load_attendance()
            messagebox.showinfo("Success", "✅ Attendance recorded successfully")
        except Exception as e:
            db.session.rollback()
            messagebox.showerror("Error", str(e))

    def load_attendance(self):
        for row in self.attend_tree.get_children():
            self.attend_tree.delete(row)
        for a in Attendance.query.all():
            self.attend_tree.insert("", "end", values=(a.id, a.student_id, a.class_id, a.date, a.status))

from models import User

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - School Management")
        self.root.geometry("400x250")

        tk.Label(root, text="🔐 Login to School Management", font=("Arial", 14, "bold")).pack(pady=20)

        tk.Label(root, text="Email").pack()
        self.email_entry = tk.Entry(root, width=30)
        self.email_entry.pack(pady=5)

        tk.Label(root, text="Password").pack()
        self.password_entry = tk.Entry(root, show="*", width=30)
        self.password_entry.pack(pady=5)

        ttk.Button(root, text="Login", command=self.login).pack(pady=15)

    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
                    messagebox.showinfo("Success", f"✅ Welcome {user.email} ({user.role})")
                    self.root.destroy()

        if user.role == "admin":
                    dashboard_root = tk.Tk()
                    SchoolGUI(dashboard_root)
                    dashboard_root.mainloop()

        elif user.role == "teacher" and user.teacher:
                    dashboard_root = tk.Tk()
                    TeacherGUI(dashboard_root, user.teacher)  # pass Teacher model
                    dashboard_root.mainloop()

        elif user.role == "student" and user.student:
                    dashboard_root = tk.Tk()
                    StudentGUI(dashboard_root, user.student)  # pass Student model
                    dashboard_root.mainloop()
        else:
                    messagebox.showerror("Error", "❌ Invalid email or password")

# ------------------------------
# Teacher Dashboard
# ------------------------------
class TeacherGUI(SchoolGUI):
    def __init__(self, root, user):
        self.user = user
        self.root = root
        self.root.title(f"Teacher Dashboard - {user.email}")

        # Load base GUI
        super().__init__(root)

        # Remove admin-only tabs
        self.tabControl.forget(self.student_tab)
        self.tabControl.forget(self.teacher_tab)

        # Only allow managing their own classes
        messagebox.showinfo("Info", "📘 Teacher mode: You can only manage your classes.")


# ------------------------------
# Student Dashboard
# ------------------------------
class StudentGUI:
    def __init__(self, root, user):
        self.user = user
        self.root = root
        self.root.title(f"Student Dashboard - {user.email}")
        self.root.geometry("700x500")

        title = tk.Label(root, text="🎓 Student Dashboard",
                         font=("Arial", 16, "bold"), bg="#4a90e2", fg="white", pady=10)
        title.pack(fill="x")

        tabControl = ttk.Notebook(root)

        self.grades_tab = ttk.Frame(tabControl)
        self.attendance_tab = ttk.Frame(tabControl)

        tabControl.add(self.grades_tab, text="My Grades")
        tabControl.add(self.attendance_tab, text="My Attendance")

        tabControl.pack(expand=1, fill="both")

        self.setup_grades_tab()
        self.setup_attendance_tab()

    def setup_grades_tab(self):
        self.grade_tree = ttk.Treeview(self.grades_tab,
                                       columns=("Class ID", "Grade"), show='headings')
        for col in ("Class ID","Grade"):
            self.grade_tree.heading(col, text=col)
            self.grade_tree.column(col, anchor="center")
        self.grade_tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_grades()

    def setup_attendance_tab(self):
        self.attend_tree = ttk.Treeview(self.attendance_tab,
                                        columns=("Class ID", "Date", "Status"), show='headings')
        for col in ("Class ID","Date","Status"):
            self.attend_tree.heading(col, text=col)
            self.attend_tree.column(col, anchor="center")
        self.attend_tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_attendance()

    def load_grades(self):
        from models import Grade, Enrollment, Student
        student = Student.query.filter_by(name=self.user.email).first()  # Example link
        if not student:
            return
        for g in Grade.query.filter_by(student_id=student.id).all():
            self.grade_tree.insert("", "end", values=(g.class_id, g.grade))

    def load_attendance(self):
        from models import Attendance, Student
        student = Student.query.filter_by(name=self.user.email).first()  # Example link
        if not student:
            return
        for a in Attendance.query.filter_by(student_id=student.id).all():
            self.attend_tree.insert("", "end", values=(a.class_id, a.date, a.status))


# ------------------------------
# Entry point
# ------------------------------
if __name__ == "__main__":
    app.app_context().push()
    root = tk.Tk()
    login = LoginWindow(root)
    root.mainloop()