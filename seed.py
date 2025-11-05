from extensions import db
from models import User, Student, Teacher, Class, Enrollment, Grade, Attendance
from werkzeug.security import generate_password_hash
import datetime

def seed_data():
    # -----------------------------
    # Reset database
    # -----------------------------
    db.drop_all()
    db.create_all()

    # -----------------------------
    # Create Admin User
    # -----------------------------
    admin = User(
        email="admin@example.com",
        role="admin",
        password_hash=generate_password_hash("admin123")
    )
    db.session.add(admin)

    # -----------------------------
    # Create Teachers + Users
    # -----------------------------
    teacher1 = Teacher(name="Alice Johnson", subject="Mathematics")
    teacher2 = Teacher(name="Bob Smith", subject="Science")
    db.session.add_all([teacher1, teacher2])
    db.session.flush()  # ensures teacher IDs exist

    teacher_user1 = User(
        email="alice@school.com",
        role="teacher",
        password_hash=generate_password_hash("teacher123"),
        teacher_id=teacher1.id
    )
    teacher_user2 = User(
        email="bob@school.com",
        role="teacher",
        password_hash=generate_password_hash("teacher123"),
        teacher_id=teacher2.id
    )
    db.session.add_all([teacher_user1, teacher_user2])

    # -----------------------------
    # Create Students + Users
    # -----------------------------
    student1 = Student(name="Charlie Brown", age=14, grade="8A")
    student2 = Student(name="Daisy Miller", age=15, grade="9B")
    student3 = Student(name="Ethan Clark", age=13, grade="7C")
    db.session.add_all([student1, student2, student3])
    db.session.flush()  # ensures student IDs exist

    student_user1 = User(
        email="charlie@student.com",
        role="student",
        password_hash=generate_password_hash("student123"),
        student_id=student1.id
    )
    student_user2 = User(
        email="daisy@student.com",
        role="student",
        password_hash=generate_password_hash("student123"),
        student_id=student2.id
    )
    student_user3 = User(
        email="ethan@student.com",
        role="student",
        password_hash=generate_password_hash("student123"),
        student_id=student3.id
    )
    db.session.add_all([student_user1, student_user2, student_user3])

    # -----------------------------
    # Create Classes (use teacher_id)
    # -----------------------------
    class1 = Class(name="Algebra I", teacher_id=teacher1.id)
    class2 = Class(name="Biology", teacher_id=teacher2.id)
    db.session.add_all([class1, class2])
    db.session.flush()

    # -----------------------------
    # Enrollments
    # -----------------------------
    enrollments = [
        Enrollment(student_id=student1.id, class_id=class1.id),
        Enrollment(student_id=student2.id, class_id=class1.id),
        Enrollment(student_id=student3.id, class_id=class2.id),
    ]
    db.session.add_all(enrollments)

    # -----------------------------
    # Grades
    # -----------------------------
    grades = [
        Grade(student_id=student1.id, class_id=class1.id, grade="A"),
        Grade(student_id=student2.id, class_id=class1.id, grade="B"),
        Grade(student_id=student3.id, class_id=class2.id, grade="A-"),
    ]
    db.session.add_all(grades)

    # -----------------------------
    # Attendance
    # -----------------------------
    attendance = [
        Attendance(student_id=student1.id, class_id=class1.id,
                   date=datetime.date(2025, 9, 20), status="Present"),
        Attendance(student_id=student2.id, class_id=class1.id,
                   date=datetime.date(2025, 9, 20), status="Absent"),
        Attendance(student_id=student3.id, class_id=class2.id,
                   date=datetime.date(2025, 9, 20), status="Present"),
    ]
    db.session.add_all(attendance)

    # Commit all changes
    db.session.commit()

    print("✅ Database seeded successfully with linked users, students, teachers, classes, enrollments, grades, and attendance.")