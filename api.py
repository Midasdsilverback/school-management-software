from flask import Blueprint, jsonify, request
from models import Student, Teacher, Class, Enrollment, Grade, Attendance
from extensions import db
import datetime

api_bp = Blueprint('api', __name__)

# -------------------
# Students
# -------------------
@api_bp.route("/students", methods=["GET"])
def get_students():
    return jsonify([{"id": s.id, "name": s.name, "age": s.age, "grade": s.grade} for s in Student.query.all()])

@api_bp.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    s = Student.query.get_or_404(student_id)
    return jsonify({"id": s.id, "name": s.name, "age": s.age, "grade": s.grade})

@api_bp.route("/students", methods=["POST"])
def add_student():
    data = request.json
    student = Student(name=data["name"], age=data["age"], grade=data["grade"])
    db.session.add(student)
    db.session.commit()
    return jsonify({"message": "Student added", "id": student.id}), 201

# -------------------
# Teachers
# -------------------
@api_bp.route("/teachers", methods=["GET"])
def get_teachers():
    return jsonify([{"id": t.id, "name": t.name, "subject": t.subject} for t in Teacher.query.all()])

@api_bp.route("/teachers", methods=["POST"])
def add_teacher():
    data = request.json
    teacher = Teacher(name=data["name"], subject=data["subject"])
    db.session.add(teacher)
    db.session.commit()
    return jsonify({"message": "Teacher added", "id": teacher.id}), 201

# -------------------
# Classes
# -------------------
@api_bp.route("/classes", methods=["GET"])
def get_classes():
    return jsonify([{"id": c.id, "name": c.name, "teacher_id": c.teacher_id} for c in Class.query.all()])

@api_bp.route("/classes", methods=["POST"])
def add_class():
    data = request.json
    class_ = Class(name=data["name"], teacher_id=data["teacher_id"])
    db.session.add(class_)
    db.session.commit()
    return jsonify({"message": "Class added", "id": class_.id}), 201

# -------------------
# Enrollments
# -------------------
@api_bp.route("/enrollments", methods=["GET"])
def get_enrollments():
    return jsonify([{"id": e.id, "student_id": e.student_id, "class_id": e.class_id} for e in Enrollment.query.all()])

@api_bp.route("/enrollments", methods=["POST"])
def add_enrollment():
    data = request.json
    enrollment = Enrollment(student_id=data["student_id"], class_id=data["class_id"])
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({"message": "Enrollment added", "id": enrollment.id}), 201

# -------------------
# Grades
# -------------------
@api_bp.route("/grades", methods=["GET"])
def get_grades():
    return jsonify([{"id": g.id, "student_id": g.student_id, "class_id": g.class_id, "grade": g.grade} for g in Grade.query.all()])

@api_bp.route("/grades", methods=["POST"])
def add_grade():
    data = request.json
    grade = Grade(student_id=data["student_id"], class_id=data["class_id"], grade=data["grade"])
    db.session.add(grade)
    db.session.commit()
    return jsonify({"message": "Grade added", "id": grade.id}), 201

# -------------------
# Attendance
# -------------------
@api_bp.route("/attendance", methods=["GET"])
def get_attendance():
    return jsonify([{
        "id": a.id,
        "student_id": a.student_id,
        "class_id": a.class_id,
        "date": a.date.isoformat(),
        "status": a.status
    } for a in Attendance.query.all()])

@api_bp.route("/attendance", methods=["POST"])
def add_attendance():
    data = request.json
    date = datetime.datetime.strptime(data["date"], "%Y-%m-%d").date()
    attendance = Attendance(student_id=data["student_id"], class_id=data["class_id"], date=date, status=data["status"])
    db.session.add(attendance)
    db.session.commit()
    return jsonify({"message": "Attendance added", "id": attendance.id}), 201