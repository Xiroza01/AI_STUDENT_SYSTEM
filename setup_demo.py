import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('instance/ai_student.sqlite')
c = conn.cursor()

# Create actual student test user
c.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)", 
         ('student1', generate_password_hash('pass123'), 'student'))
user_id = c.lastrowid

if user_id == 0:
    c.execute("SELECT id FROM users WHERE username='student1'")
    user_id = c.fetchone()[0]

c.execute("INSERT OR IGNORE INTO students (user_id, name, enrollment_number, course, subjects) VALUES (?, ?, ?, ?, ?)",
         (user_id, 'Alice Smith', 'EN2024001', 'B.Tech CS', 'Python, Math, AI'))
student_id = c.lastrowid

if student_id == 0:
    c.execute("SELECT id FROM students WHERE enrollment_number='EN2024001'")
    student_id = c.fetchone()[0]

# Add dummy academic records
records = [
    (student_id, 80.5, 75.0, 90.0, 'Fall 2023'),
    (student_id, 85.0, 88.0, 95.0, 'Spring 2024'),
    (student_id, 65.0, 50.0, 70.0, 'Fall 2024')
]

c.executemany("INSERT INTO academic_records (student_id, exam_score, assignment_score, attendance_percentage, term) VALUES (?, ?, ?, ?, ?)", records)

conn.commit()
conn.close()
print("Demo data seeded successfully.")
