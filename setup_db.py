import mysql.connector
from config import Config

# Connect to MySQL (without database)
db = mysql.connector.connect(
    host=Config.MYSQL_HOST,
    user=Config.MYSQL_USER,
    password=Config.MYSQL_PASSWORD
)

cursor = db.cursor()
cursor.execute("DROP DATABASE IF EXISTS academic_advisor_bot")
cursor.execute("CREATE DATABASE academic_advisor_bot")
db.commit()
db.close()

# Now connect to the database and create tables
from app.models import create_tables
db = mysql.connector.connect(
    host=Config.MYSQL_HOST,
    user=Config.MYSQL_USER,
    password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DB
)
create_tables(db)

# Insert sample data
from werkzeug.security import generate_password_hash

cursor = db.cursor()

# Realistic users with proper academic data
users = [
    # Admin
    ('admin', generate_password_hash('admin123'), 'admin', 'admin@citnorthcampus.edu.in', 'Dr. Rajesh Kumar', None, None, '9845012345', '1978-12-15', 'male', 'CIT North Campus, Gubbi, Tumkur', None, 'Administration', None),
    
    # Faculty members
    ('dr_priya', generate_password_hash('faculty123'), 'faculty', 'priya.sharma@citnorthcampus.edu.in', 'Dr. Priya Sharma', None, 'CIT001', '9845012346', '1982-03-22', 'female', 'Bangalore, Karnataka', None, 'Computer Science Engineering', 'Data Structures and Algorithms'),
    ('prof_kumar', generate_password_hash('faculty123'), 'faculty', 'arun.kumar@citnorthcampus.edu.in', 'Prof. Arun Kumar', None, 'CIT002', '9845012347', '1980-07-18', 'male', 'Mysore, Karnataka', None, 'Electronics and Communication', 'Digital Electronics'),
    ('dr_swathi', generate_password_hash('faculty123'), 'faculty', 'swathi.nair@citnorthcampus.edu.in', 'Dr. Swathi Nair', None, 'CIT003', '9845012348', '1985-11-08', 'female', 'Kochi, Kerala', None, 'Information Science', 'Database Management Systems'),
    ('prof_rajesh', generate_password_hash('faculty123'), 'faculty', 'rajesh.patel@citnorthcampus.edu.in', 'Prof. Rajesh Patel', None, 'CIT004', '9845012349', '1979-05-12', 'male', 'Pune, Maharashtra', None, 'Mechanical Engineering', 'Thermodynamics'),
    
    # Students - 4th Semester CSE
    ('arjun_cse', generate_password_hash('student123'), 'student', 'arjun.reddy@student.citnorth.edu.in', 'Arjun Reddy', '1CG20CS001', None, '9876543210', '2003-01-15', 'male', 'Hyderabad, Telangana', 'Computer Science Engineering', None, None),
    ('preethi_cse', generate_password_hash('student123'), 'student', 'preethi.krishna@student.citnorth.edu.in', 'Preethi Krishna', '1CG20CS015', None, '9876543211', '2002-09-23', 'female', 'Coimbatore, Tamil Nadu', 'Computer Science Engineering', None, None),
    ('rohit_cse', generate_password_hash('student123'), 'student', 'rohit.sharma@student.citnorth.edu.in', 'Rohit Sharma', '1CG20CS032', None, '9876543212', '2003-03-07', 'male', 'Delhi, India', 'Computer Science Engineering', None, None),
    
    # Students - 4th Semester ECE  
    ('kavya_ece', generate_password_hash('student123'), 'student', 'kavya.rao@student.citnorth.edu.in', 'Kavya Rao', '1CG20EC008', None, '9876543213', '2002-12-11', 'female', 'Mangalore, Karnataka', 'Electronics and Communication Engineering', None, None),
    ('aditya_ece', generate_password_hash('student123'), 'student', 'aditya.jain@student.citnorth.edu.in', 'Aditya Jain', '1CG20EC021', None, '9876543214', '2003-05-19', 'male', 'Jaipur, Rajasthan', 'Electronics and Communication Engineering', None, None),
    
    # Students - 4th Semester ISE
    ('sneha_ise', generate_password_hash('student123'), 'student', 'sneha.gupta@student.citnorth.edu.in', 'Sneha Gupta', '1CG20IS004', None, '9876543215', '2002-08-30', 'female', 'Lucknow, Uttar Pradesh', 'Information Science Engineering', None, None),
    ('vikram_ise', generate_password_hash('student123'), 'student', 'vikram.singh@student.citnorth.edu.in', 'Vikram Singh', '1CG20IS018', None, '9876543216', '2003-02-14', 'male', 'Chandigarh, India', 'Information Science Engineering', None, None),
    
    # Students - 4th Semester Mechanical
    ('ananya_mech', generate_password_hash('student123'), 'student', 'ananya.iyer@student.citnorth.edu.in', 'Ananya Iyer', '1CG20ME012', None, '9876543217', '2002-11-25', 'female', 'Chennai, Tamil Nadu', 'Mechanical Engineering', None, None),
]

for user in users:
    cursor.execute("INSERT INTO users (username, password, role, email, name, usn, faculty_id, phone_no, dob, gender, address, course, department, subject) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", user)

# Realistic 4th Semester Engineering Courses
courses = [
    # Computer Science Engineering - 4th Semester
    ('Data Structures and Algorithms', 'CS401', 2),  # Dr. Priya Sharma
    ('Object Oriented Programming with Java', 'CS402', 2),
    ('Computer Organization and Architecture', 'CS403', 2),
    ('Discrete Mathematical Structures', 'CS404', 2),
    
    # Electronics and Communication Engineering - 4th Semester  
    ('Digital Electronics', 'EC401', 3),  # Prof. Arun Kumar
    ('Network Analysis and Synthesis', 'EC402', 3),
    ('Electronic Devices and Circuits', 'EC403', 3),
    ('Signals and Systems', 'EC404', 3),
    
    # Information Science Engineering - 4th Semester
    ('Database Management Systems', 'IS401', 4),  # Dr. Swathi Nair
    ('Software Engineering', 'IS402', 4),
    ('Web Technologies', 'IS403', 4), 
    ('Computer Networks', 'IS404', 4),
    
    # Mechanical Engineering - 4th Semester
    ('Thermodynamics', 'ME401', 5),  # Prof. Rajesh Patel
    ('Fluid Mechanics', 'ME402', 5),
    ('Manufacturing Processes', 'ME403', 5),
    ('Engineering Materials', 'ME404', 5),
    
    # Common subjects for all branches
    ('Environmental Science', 'CV401', 2),
    ('Constitution of India', 'HS401', 3),
]

for course in courses:
    cursor.execute("INSERT INTO courses (name, code, faculty_id) VALUES (%s, %s, %s)", course)

# Sample attendance records - Key students only
attendance = [
    # Arjun Reddy (CSE) - Mixed attendance pattern
    (6, 1, '2024-10-01', 'present'), (6, 1, '2024-10-03', 'present'), (6, 1, '2024-10-08', 'absent'), (6, 1, '2024-10-10', 'present'),
    (6, 2, '2024-10-02', 'present'), (6, 2, '2024-10-09', 'present'), (6, 2, '2024-10-11', 'absent'),
    
    # Preethi Krishna (CSE) - Excellent attendance  
    (7, 1, '2024-10-01', 'present'), (7, 1, '2024-10-03', 'present'), (7, 1, '2024-10-08', 'present'), (7, 1, '2024-10-10', 'present'),
    (7, 2, '2024-10-02', 'present'), (7, 2, '2024-10-04', 'present'), (7, 2, '2024-10-09', 'present'),
    
    # Kavya Rao (ECE) - Good attendance
    (9, 5, '2024-10-01', 'present'), (9, 5, '2024-10-03', 'present'), (9, 5, '2024-10-08', 'present'), (9, 5, '2024-10-10', 'absent'),
    
    # Sneha Gupta (ISE) - Perfect attendance
    (11, 9, '2024-10-01', 'present'), (11, 9, '2024-10-03', 'present'), (11, 9, '2024-10-08', 'present'), (11, 9, '2024-10-10', 'present'),
]

for att in attendance:
    cursor.execute("INSERT INTO attendance (student_id, course_id, date, status) VALUES (%s, %s, %s, %s)", att)

# Realistic academic assignments
assignments = [
    # Data Structures and Algorithms
    (1, 'Stack and Queue Implementation', 'Implement Stack and Queue using arrays and linked lists. Submit source code with proper documentation.', '2024-10-20'),
    (1, 'Binary Tree Traversal', 'Write programs for Inorder, Preorder and Postorder traversal of binary trees.', '2024-11-01'),
    
    # Java Programming  
    (2, 'Inheritance and Polymorphism', 'Create a class hierarchy demonstrating inheritance and method overriding in Java.', '2024-10-18'),
    (2, 'Exception Handling Project', 'Develop a banking application with proper exception handling mechanisms.', '2024-10-25'),
    
    # Digital Electronics
    (5, 'Logic Gate Design', 'Design and simulate combinational circuits using basic logic gates.', '2024-10-22'),
    (5, 'Counter Circuit Analysis', 'Analyze synchronous and asynchronous counter circuits with timing diagrams.', '2024-11-05'),
    
    # Database Management Systems
    (9, 'ER Diagram Design', 'Design ER diagram for Library Management System with proper relationships.', '2024-10-19'),
    (9, 'SQL Query Assignment', 'Write complex SQL queries involving joins, subqueries and aggregate functions.', '2024-10-28'),
    
    # Thermodynamics
    (13, 'Heat Engine Analysis', 'Analyze the performance of Otto and Diesel cycles with numerical problems.', '2024-10-24'),
    (13, 'Entropy Calculation', 'Solve numerical problems on entropy changes in various thermodynamic processes.', '2024-11-02'),
]

for assign in assignments:
    cursor.execute("INSERT INTO assignments (course_id, title, description, deadline) VALUES (%s, %s, %s, %s)", assign)

# Previous semester results - Optimized
results = [
    # CSE Students  
    (6, 1, 'A'), (6, 2, 'B+'), (6, 3, 'A-'), (6, 4, 'B'),     # Arjun - Good performer
    (7, 1, 'A+'), (7, 2, 'A'), (7, 3, 'A-'), (7, 4, 'A'),     # Preethi - Excellent
    (8, 1, 'B'), (8, 2, 'B-'), (8, 3, 'C+'), (8, 4, 'B'),     # Rohit - Average
    
    # ECE Students
    (9, 5, 'A-'), (9, 6, 'B+'), (9, 7, 'A'), (9, 8, 'B+'),    # Kavya - Good
    
    # ISE Students  
    (11, 9, 'A+'), (11, 10, 'A-'), (11, 11, 'B+'), (11, 12, 'A'), # Sneha - Strong
    
    # Mechanical Students
    (13, 13, 'A-'), (13, 14, 'B+'), (13, 15, 'A'), (13, 16, 'B+'), # Ananya - Practical
]

for res in results:
    cursor.execute("INSERT INTO results (student_id, course_id, grade) VALUES (%s, %s, %s)", res)

# Realistic 4th Semester Timetable - CSE Section A
timetable = [
    # Monday
    (1, 'Monday', '09:00-10:00'),   # Data Structures and Algorithms
    (2, 'Monday', '10:00-11:00'),   # Java Programming
    (3, 'Monday', '11:00-12:00'),   # Computer Organization
    (17, 'Monday', '14:00-15:00'),  # Environmental Science
    
    # Tuesday  
    (4, 'Tuesday', '09:00-10:00'),  # Discrete Mathematics
    (1, 'Tuesday', '10:00-11:00'),  # Data Structures Lab
    (2, 'Tuesday', '11:00-12:00'),  # Java Programming
    (3, 'Tuesday', '14:00-15:00'),  # Computer Organization
    
    # Wednesday
    (2, 'Wednesday', '09:00-10:00'), # Java Lab
    (4, 'Wednesday', '10:00-11:00'), # Discrete Mathematics  
    (1, 'Wednesday', '11:00-12:00'), # Data Structures
    (18, 'Wednesday', '14:00-15:00'), # Constitution of India
    
    # Thursday
    (3, 'Thursday', '09:00-10:00'),  # Computer Organization Lab
    (1, 'Thursday', '10:00-11:00'),  # Data Structures
    (2, 'Thursday', '11:00-12:00'),  # Java Programming
    (4, 'Thursday', '14:00-15:00'),  # Discrete Mathematics
    
    # Friday
    (17, 'Friday', '09:00-10:00'),   # Environmental Science
    (18, 'Friday', '10:00-11:00'),   # Constitution of India
    (1, 'Friday', '11:00-12:00'),    # Data Structures Tutorial
    (3, 'Friday', '14:00-15:00'),    # Computer Organization
]

for tt in timetable:
    cursor.execute("INSERT INTO timetable (course_id, day, time) VALUES (%s, %s, %s)", tt)

# Realistic academic announcements
announcements = [
    ('Mid-Semester Examination Schedule - October 2024', 'The mid-semester examinations for 4th semester will be conducted from October 21-26, 2024. Students are requested to check the detailed timetable on the notice board. All examinations will be held in the main examination hall. Report 30 minutes before exam time.', '2024-10-12'),
    
    ('Technical Fest - TECHNOVA 2024', 'CIT North Campus proudly presents TECHNOVA 2024, our annual technical festival from November 15-17, 2024. Registration for various events including coding competitions, robotics, paper presentations, and project exhibitions is now open. Last date for registration: November 1, 2024.', '2024-10-08'),
    
    ('Industry Expert Lecture Series', 'Distinguished guest lecture by Mr. Vikram Chandra, Senior Software Architect at Infosys, on "Future of AI in Software Development" scheduled for October 18, 2024, at 2:00 PM in the main auditorium. All CSE and ISE students are encouraged to attend.', '2024-10-14'),
    
    ('Library Extended Hours', 'The college library will remain open till 9:00 PM during weekdays and 6:00 PM on Saturdays for the convenience of students preparing for mid-semester examinations. Sunday timings remain 10:00 AM to 4:00 PM.', '2024-10-10'),
    
    ('Hostel Fee Payment Reminder', 'Students residing in college hostels are reminded that the hostel fee for the current semester is due by October 20, 2024. Late payment will attract a penalty of Rs. 500. Please make payments at the accounts section during office hours.', '2024-10-13'),
    
    ('Campus Placement Drive - TCS', 'Tata Consultancy Services will be conducting an on-campus recruitment drive for final year students on October 25-26, 2024. Eligible students should submit their applications through the placement cell by October 19, 2024. Minimum CGPA requirement: 6.5', '2024-10-11'),
]

for announcement in announcements:
    cursor.execute("INSERT INTO announcements (title, content, date) VALUES (%s, %s, %s)", announcement)

# Optimized fee records - Key examples only
fees = [
    # Tuition fees (all students paid)
    (6, 75000.00, '2024-07-15', 'paid'),   # Arjun - On time
    (7, 75000.00, '2024-07-10', 'paid'),   # Preethi - Early
    (8, 75000.00, '2024-08-05', 'paid'),   # Rohit - Late
    (9, 75000.00, '2024-07-20', 'paid'),   # Kavya - On time
    (11, 75000.00, '2024-07-12', 'paid'),  # Sneha - Early
    (13, 75000.00, '2024-07-22', 'paid'),  # Ananya - On time
    
    # Additional fees (varied status)
    (6, 5000.00, '2024-10-20', 'pending'), # Arjun hostel pending
    (7, 2500.00, '2024-10-20', 'paid'),    # Preethi bus paid  
    (8, 500.00, '2024-10-20', 'pending'),  # Rohit late fee
    (9, 5000.00, '2024-10-20', 'paid'),    # Kavya hostel paid
    (11, 5000.00, '2024-10-15', 'paid'),   # Sneha hostel early
]

for fee in fees:
    cursor.execute("INSERT INTO fees (student_id, amount, due_date, status) VALUES (%s, %s, %s, %s)", fee)

# Comprehensive study notes by faculty
notes = [
    # Data Structures and Algorithms - Dr. Priya Sharma
    (1, 'Data Structures', 'Arrays and Linked Lists', 'Detailed comparison between arrays and linked lists. Array advantages: O(1) access time, memory locality. Linked list advantages: Dynamic size, efficient insertion/deletion. Implementation details and time complexity analysis included.', 2),
    (1, 'Data Structures', 'Stack Applications', 'Real-world applications of stacks: Expression evaluation, function call management, undo operations in editors, browser back button functionality, and memory management in recursion.', 2),
    (1, 'Data Structures', 'Binary Trees', 'Introduction to binary trees, types of binary trees (complete, perfect, balanced), tree traversal algorithms (inorder, preorder, postorder), and applications in expression trees and decision trees.', 2),
    
    # Java Programming - Dr. Priya Sharma  
    (2, 'Java Programming', 'Object-Oriented Concepts', 'Core OOP principles in Java: Encapsulation (data hiding through private variables), Inheritance (IS-A relationship), Polymorphism (method overriding and overloading), and Abstraction (interfaces and abstract classes).', 2),
    (2, 'Java Programming', 'Exception Handling', 'Comprehensive guide to Java exception handling: try-catch blocks, finally clause, custom exceptions, checked vs unchecked exceptions, and best practices for error management in enterprise applications.', 2),
    
    # Digital Electronics - Prof. Arun Kumar
    (5, 'Digital Electronics', 'Boolean Algebra', 'Fundamental laws of Boolean algebra: Commutative, Associative, Distributive laws. De Morgan theorem applications. Simplification techniques using K-maps for 3 and 4 variable functions.', 3),
    (5, 'Digital Electronics', 'Sequential Circuits', 'Introduction to flip-flops (SR, JK, D, T), state diagrams, state tables, and counter design. Synchronous vs asynchronous counters with timing analysis and applications.', 3),
    
    # Database Management Systems - Dr. Swathi Nair
    (9, 'Database Systems', 'Normalization Techniques', 'Database normalization process: 1NF (atomic values), 2NF (partial dependency elimination), 3NF (transitive dependency removal), BCNF (Boyce-Codd Normal Form). Practical examples with student database schema.', 4),
    (9, 'Database Systems', 'SQL Query Optimization', 'Advanced SQL concepts: Complex joins (inner, outer, self), subqueries, correlated queries, aggregate functions with GROUP BY and HAVING clauses. Query execution plans and optimization techniques.', 4),
    
    # Thermodynamics - Prof. Rajesh Patel
    (13, 'Thermodynamics', 'First Law of Thermodynamics', 'Energy conservation principle: Internal energy, heat transfer, and work done relationships. Applications in closed and open systems. Enthalpy concept and its significance in engineering processes.', 5),
    (13, 'Thermodynamics', 'Carnot Cycle Analysis', 'Idealized heat engine cycle: Reversible isothermal and adiabatic processes. Efficiency calculations and comparison with real heat engines (Otto, Diesel, Brayton cycles).', 5),
]

for note in notes:
    cursor.execute("INSERT INTO notes (course_id, subject, title, content, faculty_id) VALUES (%s, %s, %s, %s, %s)", note)

# Student course enrollments - Optimized without repetition
def create_enrollments():
    enrollments = []
    
    # CSE Students (IDs 6, 7, 8) - Courses 1-4, 17-18
    cse_courses = [1, 2, 3, 4, 17, 18]
    for student_id in [6, 7, 8]:
        for course_id in cse_courses:
            enrollments.append((student_id, course_id))
    
    # ECE Students (IDs 9, 10) - Courses 5-8, 17-18  
    ece_courses = [5, 6, 7, 8, 17, 18]
    for student_id in [9, 10]:
        for course_id in ece_courses:
            enrollments.append((student_id, course_id))
    
    # ISE Students (IDs 11, 12) - Courses 9-12, 17-18
    ise_courses = [9, 10, 11, 12, 17, 18]
    for student_id in [11, 12]:
        for course_id in ise_courses:
            enrollments.append((student_id, course_id))
    
    # Mechanical Students (ID 13) - Courses 13-18
    mech_courses = [13, 14, 15, 16, 17, 18]
    for course_id in mech_courses:
        enrollments.append((13, course_id))
    
    return enrollments

enrollments = create_enrollments()

for enrollment in enrollments:
    cursor.execute("INSERT INTO student_courses (student_id, course_id) VALUES (%s, %s)", enrollment)

db.commit()
db.close()

print("🎓 Database created successfully with realistic academic data!")
print("📊 Data Summary:")
print("   • 1 Admin: Dr. Rajesh Kumar")
print("   • 4 Faculty members across CSE, ECE, ISE, and Mechanical departments")  
print("   • 8 Students from 4th semester - various engineering branches")
print("   • 18 Courses covering 4th semester curriculum")
print("   • Realistic attendance, assignments, results, and fee records")
print("   • Comprehensive study notes and current announcements")
print("\n🔐 Login Credentials:")
print("   Admin: username='admin', password='admin123'")
print("   Faculty: username='dr_priya', password='faculty123' (and others)")
print("   Students: username='arjun_cse', password='student123' (and others)")
print("\n✅ Ready to run the Academic Advisor Bot with realistic data!")