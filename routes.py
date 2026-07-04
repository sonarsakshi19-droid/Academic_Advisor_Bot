from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from app.models import *
from app import login_manager
from app.chatbot import chatbot

bp = Blueprint('main', __name__)

@login_manager.user_loader
def load_user(user_id):
    db = get_db()
    user_data = get_user_by_id(db, int(user_id))
    if user_data:
        return User(user_data['id'], user_data['username'], user_data['role'])
    return None

class User:
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role
        self.is_active = True

    def get_id(self):
        return str(self.id)

    def is_authenticated(self):
        return True

    def is_anonymous(self):
        return False

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        user_data = get_user_by_username(db, username)
        if user_data and check_password_hash(user_data['password'], password):
            user = User(user_data['id'], user_data['username'], user_data['role'])
            login_user(user)
            if user.role == 'admin':
                return redirect(url_for('main.admin_dashboard'))
            elif user.role == 'faculty':
                return redirect(url_for('main.faculty_dashboard'))
            else:
                return redirect(url_for('main.student_dashboard'))
        flash('Invalid credentials')
    return render_template('login.html')

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        return redirect(url_for('main.admin_dashboard'))
    elif current_user.role == 'faculty':
        return redirect(url_for('main.faculty_dashboard'))
    elif current_user.role == 'student':
        return redirect(url_for('main.student_dashboard'))
    else:
        return redirect(url_for('main.index'))

@bp.route('/admin')
@login_required
def admin_dashboard():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    db = get_db()
    users = get_all_users(db)
    courses = get_courses(db)
    announcements = get_announcements(db)
    students = get_students(db)
    faculty = get_faculty_by_department(db, '') if get_faculty_by_department else []
    return render_template('admin_dashboard.html', users=users, courses=courses, announcements=announcements, students=students, faculty=faculty)

@bp.route('/admin/add_user', methods=['POST'])
@login_required
def add_user_route():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    username = request.form['username']
    password = generate_password_hash(request.form['password'])
    role = request.form['role']
    email = request.form['email']
    name = request.form['name']
    
    # Additional fields based on role
    usn = request.form.get('usn') if role == 'student' else None
    faculty_id = request.form.get('faculty_id') if role == 'faculty' else None
    phone_no = request.form.get('phone_no')
    dob = request.form.get('dob')
    gender = request.form.get('gender')
    address = request.form.get('address')
    course = request.form.get('course') if role == 'student' else None
    department = request.form.get('department') if role in ['faculty', 'admin'] else None
    subject = request.form.get('subject') if role == 'faculty' else None
    
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""INSERT INTO users (username, password, role, email, name, usn, faculty_id, 
                      phone_no, dob, gender, address, course, department, subject) 
                      VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                   (username, password, role, email, name, usn, faculty_id, phone_no, dob, gender, address, course, department, subject))
    db.commit()
    return redirect(url_for('main.admin_dashboard'))

@bp.route('/admin/add_course', methods=['POST'])
@login_required
def add_course():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    name = request.form['name']
    code = request.form['code']
    faculty_id = request.form['faculty_id']
    db = get_db()
    add_course(db, name, code, faculty_id)
    return redirect(url_for('main.admin_dashboard'))

@bp.route('/faculty')
@login_required
def faculty_dashboard():
    if current_user.role != 'faculty':
        return redirect(url_for('main.index'))
    db = get_db()
    
    # Get complete faculty profile from database
    faculty_profile = get_user_by_id(db, current_user.id)
    
    courses = get_courses_by_faculty(db, current_user.id)
    notes = []
    
    # Get notes for all courses
    for course in courses:
        course_notes = get_notes_by_course(db, course['id'])
        notes.extend(course_notes)
    
    # Get students with their specific enrolled courses for this faculty
    students = get_students_with_courses_by_faculty(db, current_user.id)
    
    # Calculate some statistics
    total_courses = len(courses)
    total_students = len(students)
    total_notes = len(notes)
    
    stats = {
        'total_courses': total_courses,
        'total_students': total_students,
        'total_notes': total_notes
    }
    
    return render_template('faculty_dashboard.html', 
                         courses=courses, 
                         notes=notes, 
                         students=students, 
                         stats=stats,
                         faculty=faculty_profile)

@bp.route('/faculty/add_attendance', methods=['POST'])
@login_required
def add_attendance():
    if current_user.role != 'faculty':
        return redirect(url_for('main.index'))
    student_id = request.form['student_id']
    course_id = request.form['course_id']
    date = request.form['date']
    status = request.form['status']
    db = get_db()
    add_attendance(db, student_id, course_id, date, status)
    return redirect(url_for('main.faculty_dashboard'))

@bp.route('/faculty/add_assignment', methods=['POST'])
@login_required
def add_assignment():
    if current_user.role != 'faculty':
        return redirect(url_for('main.index'))
    course_id = request.form['course_id']
    title = request.form['title']
    description = request.form['description']
    deadline = request.form['deadline']
    db = get_db()
    add_assignment(db, course_id, title, description, deadline)
    return redirect(url_for('main.faculty_dashboard'))

@bp.route('/student')
@login_required
def student_dashboard():
    if current_user.role != 'student':
        return redirect(url_for('main.index'))
    db = get_db()
    attendance = get_attendance_by_student(db, current_user.id)
    results = get_results_by_student(db, current_user.id)
    timetable = get_timetable(db)
    assignments = get_assignments_for_student(db, current_user.id)
    fees = get_fees_by_student(db, current_user.id)
    announcements = get_announcements(db)
    
    # Get notes for subjects the student is enrolled in
    user_data = get_user_by_id(db, current_user.id)
    subject_notes = []
    if user_data and user_data.get('course'):
        # Get notes for the student's course
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT n.* FROM notes n JOIN courses c ON n.course_id = c.id WHERE c.name = %s", (user_data['course'],))
        subject_notes = cursor.fetchall()
    
    return render_template('student_dashboard.html', 
                         attendance=attendance, results=results, timetable=timetable, 
                         assignments=assignments, fees=fees, announcements=announcements, 
                         notes=subject_notes, user=user_data)

@bp.route('/admin/delete_user/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
    db.commit()
    return redirect(url_for('main.admin_dashboard'))

@bp.route('/admin/add_announcement', methods=['POST'])
@login_required
def add_announcement_route():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    title = request.form['title']
    content = request.form['content']
    date = request.form['date']
    db = get_db()
    add_announcement(db, title, content, date)
    return redirect(url_for('main.admin_dashboard'))

@bp.route('/admin/add_fee', methods=['POST'])
@login_required
def add_fee_route():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    student_id = request.form['student_id']
    amount = request.form['amount']
    due_date = request.form['due_date']
    status = request.form['status']
    db = get_db()
    add_fee(db, student_id, amount, due_date, status)
    return redirect(url_for('main.admin_dashboard'))

@bp.route('/faculty/add_note', methods=['POST'])
@login_required
def add_note_route():
    if current_user.role != 'faculty':
        return redirect(url_for('main.index'))
    course_id = request.form['course_id']
    subject = request.form['subject']
    title = request.form['title']
    content = request.form['content']
    db = get_db()
    add_note(db, course_id, subject, title, content, current_user.id)
    return redirect(url_for('main.faculty_dashboard'))

# Chatbot Routes
@bp.route('/chatbot')
@login_required
def chatbot_page():
    return render_template('chatbot.html')

@bp.route('/chatbot/message', methods=['POST'])
@login_required
def chatbot_message():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Get chatbot response
        response = chatbot.generate_response(user_message)
        
        # Add user info to response
        response['user_role'] = current_user.role
        response['user_name'] = current_user.username
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/chatbot/quick-actions')
@login_required
def chatbot_quick_actions():
    try:
        actions = chatbot.get_quick_actions()
        return jsonify({'actions': actions})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500