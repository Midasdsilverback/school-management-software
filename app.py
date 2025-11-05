from flask import Flask
import os
from extensions import db, login_manager
from flask.cli import with_appcontext
import click
import datetime

def create_app():
    app = Flask(__name__)
    base_dir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(base_dir, 'school.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'dev-secret-key'

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'

    # Import models
    from models import User, Student, Teacher, Class, Enrollment, Grade, Attendance

    # Import blueprints
    try:
        from views import main_bp
        app.register_blueprint(main_bp)
    except:
        pass
    try:
        from api import api_bp
        app.register_blueprint(api_bp, url_prefix='/api')
    except:
        pass

    # Create tables and insert initial data
    with app.app_context():
        db.create_all()

        if not User.query.filter_by(email="admin@example.com").first():
            # Admin user
            admin = User(email="admin@example.com", role="admin")
            admin.set_password("admin123")
            db.session.add(admin)

            # Sample teacher, class, student
            teacher = Teacher(name="Mr. Smith", subject="Mathematics")
            db.session.add(teacher)
            db.session.commit()

            class1 = Class(name="Math 101", teacher_id=teacher.id)
            db.session.add(class1)
            db.session.commit()

            student = Student(name="Alice Johnson", age=15, grade="10th")
            db.session.add(student)
            db.session.commit()

            enrollment = Enrollment(student_id=student.id, class_id=class1.id)
            db.session.add(enrollment)

            grade = Grade(student_id=student.id, class_id=class1.id, grade="A")
            db.session.add(grade)

            attendance = Attendance(student_id=student.id, class_id=class1.id, date=datetime.date(2025,9,23), status="Present")
            db.session.add(attendance)

            db.session.commit()
            print("✅ Initial data inserted!")

    return app

# -------------------
# CLI: Seed database
# -------------------
@click.command(name="seed")
@with_appcontext
def seed():
    from models import User, Student, Teacher, Class, Enrollment, Grade, Attendance
    db.drop_all()
    db.create_all()
    click.echo("✅ Database reseeded!")

# -------------------
# CLI: Create superuser
# -------------------
@click.command(name="createsuperuser")
@with_appcontext
def createsuperuser():
    from models import User, Student, Teacher

    email = input("Enter email: ").strip()
    password = input("Enter password: ").strip()
    role = input("Enter role (admin/teacher/student): ").strip()

    if User.query.filter_by(email=email).first():
        print(f"❌ User with email '{email}' already exists!")
        return

    user = User(email=email, role=role)
    user.set_password(password)

    if role == "student":
        student_name = input("Enter student name: ").strip()
        age = int(input("Enter student age: "))
        grade = input("Enter student grade: ")
        student = Student(name=student_name, age=age, grade=grade)
        db.session.add(student)
        db.session.flush()
        user.student_id = student.id

    elif role == "teacher":
        teacher_name = input("Enter teacher name: ").strip()
        subject = input("Enter subject: ").strip()
        teacher = Teacher(name=teacher_name, subject=subject)
        db.session.add(teacher)
        db.session.flush()
        user.teacher_id = teacher.id

    db.session.add(user)
    db.session.commit()
    print(f"✅ {role.capitalize()} user '{email}' created successfully!")

# -------------------
# Run app
# -------------------
app = create_app()
app.cli.add_command(seed)
app.cli.add_command(createsuperuser)

if __name__ == "__main__":
    app.run(debug=True)