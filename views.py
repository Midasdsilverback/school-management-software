from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from extensions import db, login_manager
from models import User, Student
from forms import LoginForm, StudentForm

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    students = Student.query.limit(10).all()
    return render_template('index.html', students=students)

@main_bp.route('/login', methods=['GET','POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('main.index'))
        flash('Invalid credentials', 'danger')
    return render_template('login.html', form=form)

@main_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@main_bp.route('/students')
@login_required
def students():
    students = Student.query.all()
    return render_template('students.html', students=students)

@main_bp.route('/students/new', methods=['GET','POST'])
@login_required
def new_student():
    form = StudentForm()
    if form.validate_on_submit():
        s = Student(first_name=form.first_name.data,
                    last_name=form.last_name.data,
                    dob=form.dob.data,
                    email=form.email.data)
        db.session.add(s)
        db.session.commit()
        flash('Student created', 'success')
        return redirect(url_for('main.students'))
    return render_template('student_form.html', form=form)

@main_bp.route('/student/<int:student_id>')
@login_required
def student_detail(student_id):
    student = Student.query.get_or_404(student_id)
    return render_template('student_detail.html', student=student)

# user loader
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))