# Database models and functions

import mysql.connector
from config import Config

def get_db():
    return mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB
    )

def create_tables(db):
    cursor = db.cursor()
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            role ENUM('admin', 'faculty', 'student') NOT NULL,
            email VARCHAR(100),
            name VARCHAR(100),
            usn VARCHAR(20),
            faculty_id VARCHAR(20),
            phone_no VARCHAR(15),
            dob DATE,
            gender ENUM('male', 'female', 'other'),
            address TEXT,
            course VARCHAR(100),
            department VARCHAR(100),
            subject VARCHAR(100)
        )
    ''')
    # Courses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            code VARCHAR(20) UNIQUE NOT NULL,
            faculty_id INT,
            FOREIGN KEY (faculty_id) REFERENCES users(id)
        )
    ''')
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            course_id INT,
            date DATE,
            status ENUM('present', 'absent'),
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    ''')
    # Assignments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assignments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_id INT,
            title VARCHAR(200),
            description TEXT,
            deadline DATE,
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    ''')
    # Results table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            course_id INT,
            grade VARCHAR(10),
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    ''')
    # Timetable table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS timetable (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_id INT,
            day VARCHAR(20),
            time VARCHAR(20),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    ''')
    # Announcements table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS announcements (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(200),
            content TEXT,
            date DATE
        )
    ''')
    # Fees table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fees (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            amount DECIMAL(10,2),
            due_date DATE,
            status ENUM('pending', 'paid'),
            FOREIGN KEY (student_id) REFERENCES users(id)
        )
    ''')
    # Notes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_id INT,
            subject VARCHAR(100),
            title VARCHAR(200),
            content TEXT,
            faculty_id INT,
            FOREIGN KEY (course_id) REFERENCES courses(id),
            FOREIGN KEY (faculty_id) REFERENCES users(id)
        )
    ''')
    # Student-Course enrollment table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS student_courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            course_id INT,
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    ''')
    db.commit()

def get_user_by_username(db, username):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    return cursor.fetchone()

def get_user_by_id(db, user_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
    return cursor.fetchone()

def get_all_users(db):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()

def add_user(db, username, password, role, email, name):
    cursor = db.cursor()
    cursor.execute("INSERT INTO users (username, password, role, email, name) VALUES (%s, %s, %s, %s, %s)",
                   (username, password, role, email, name))
    db.commit()

def get_courses(db):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses")
    return cursor.fetchall()

def add_course(db, name, code, faculty_id):
    cursor = db.cursor()
    cursor.execute("INSERT INTO courses (name, code, faculty_id) VALUES (%s, %s, %s)", (name, code, faculty_id))
    db.commit()

def get_courses_by_faculty(db, faculty_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE faculty_id = %s", (faculty_id,))
    return cursor.fetchall()

def get_students(db):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE role = 'student'")
    return cursor.fetchall()

def add_attendance(db, student_id, course_id, date, status):
    cursor = db.cursor()
    cursor.execute("INSERT INTO attendance (student_id, course_id, date, status) VALUES (%s, %s, %s, %s)",
                   (student_id, course_id, date, status))
    db.commit()

def get_attendance_by_course(db, course_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT a.*, u.name FROM attendance a JOIN users u ON a.student_id = u.id WHERE a.course_id = %s", (course_id,))
    return cursor.fetchall()

def add_assignment(db, course_id, title, description, deadline):
    cursor = db.cursor()
    cursor.execute("INSERT INTO assignments (course_id, title, description, deadline) VALUES (%s, %s, %s, %s)",
                   (course_id, title, description, deadline))
    db.commit()

def get_assignments_by_course(db, course_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM assignments WHERE course_id = %s", (course_id,))
    return cursor.fetchall()

def get_attendance_by_student(db, student_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT a.*, c.name as course_name FROM attendance a JOIN courses c ON a.course_id = c.id WHERE a.student_id = %s", (student_id,))
    return cursor.fetchall()

def get_results_by_student(db, student_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT r.*, c.name as course_name FROM results r JOIN courses c ON r.course_id = c.id WHERE r.student_id = %s", (student_id,))
    return cursor.fetchall()

def get_timetable(db):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT t.*, c.name as course_name FROM timetable t JOIN courses c ON t.course_id = c.id")
    return cursor.fetchall()

def get_assignments_for_student(db, student_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT a.*, c.name as course_name FROM assignments a JOIN courses c ON a.course_id = c.id JOIN users u ON c.faculty_id = u.id WHERE u.id IN (SELECT faculty_id FROM courses WHERE id = a.course_id)")
    # This is simplified; in reality, students are enrolled in courses
    return cursor.fetchall()

def add_announcement(db, title, content, date):
    cursor = db.cursor()
    cursor.execute("INSERT INTO announcements (title, content, date) VALUES (%s, %s, %s)", (title, content, date))
    db.commit()

def get_announcements(db):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM announcements ORDER BY date DESC")
    return cursor.fetchall()

def add_fee(db, student_id, amount, due_date, status):
    cursor = db.cursor()
    cursor.execute("INSERT INTO fees (student_id, amount, due_date, status) VALUES (%s, %s, %s, %s)", (student_id, amount, due_date, status))
    db.commit()

def get_fees_by_student(db, student_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM fees WHERE student_id = %s", (student_id,))
    return cursor.fetchall()

def add_note(db, course_id, subject, title, content, faculty_id):
    cursor = db.cursor()
    cursor.execute("INSERT INTO notes (course_id, subject, title, content, faculty_id) VALUES (%s, %s, %s, %s, %s)", (course_id, subject, title, content, faculty_id))
    db.commit()

def get_notes_by_course(db, course_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM notes WHERE course_id = %s", (course_id,))
    return cursor.fetchall()

def get_notes_by_subject(db, subject):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT n.*, c.name as course_name FROM notes n JOIN courses c ON n.course_id = c.id WHERE n.subject = %s", (subject,))
    return cursor.fetchall()

def get_students_by_course(db, course_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT u.* FROM users u JOIN student_courses sc ON u.id = sc.student_id WHERE sc.course_id = %s AND u.role = 'student'", (course_id,))
    return cursor.fetchall()

def enroll_student_in_course(db, student_id, course_id):
    cursor = db.cursor()
    cursor.execute("INSERT INTO student_courses (student_id, course_id) VALUES (%s, %s)", (student_id, course_id))
    db.commit()

def get_faculty_by_department(db, department):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE role = 'faculty' AND department = %s", (department,))
    return cursor.fetchall()

def get_unique_students_by_faculty(db, faculty_id):
    """Get unique students enrolled in any course taught by this faculty member"""
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT DISTINCT u.* 
        FROM users u 
        JOIN student_courses sc ON u.id = sc.student_id 
        JOIN courses c ON sc.course_id = c.id 
        WHERE c.faculty_id = %s AND u.role = 'student'
        ORDER BY u.name
    """, (faculty_id,))
    return cursor.fetchall()

def get_students_with_courses_by_faculty(db, faculty_id):
    """Get students with their enrolled courses for a specific faculty member"""
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT u.id, u.name, u.usn, u.email, u.phone_no, u.course as branch,
               GROUP_CONCAT(CONCAT(c.code, ': ', c.name) ORDER BY c.code SEPARATOR ' | ') as enrolled_courses
        FROM users u 
        JOIN student_courses sc ON u.id = sc.student_id 
        JOIN courses c ON sc.course_id = c.id 
        WHERE c.faculty_id = %s AND u.role = 'student'
        GROUP BY u.id, u.name, u.usn, u.email, u.phone_no, u.course
        ORDER BY u.name
    """, (faculty_id,))
    return cursor.fetchall()

# Add more functions as needed