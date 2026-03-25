DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS academic_records;
DROP TABLE IF EXISTS materials;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('admin', 'student'))
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    enrollment_number TEXT UNIQUE NOT NULL,
    course TEXT NOT NULL,
    subjects TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE academic_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    exam_score REAL NOT NULL,
    assignment_score REAL NOT NULL,
    attendance_percentage REAL NOT NULL,
    term TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students (id)
);

CREATE TABLE materials (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    filename TEXT NOT NULL,
    subject TEXT NOT NULL,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Default admin user (password is 'admin123' plaintext for MVP, but should be hashed)
-- We will hash it in Python for the MVP if we can, else store a hash here. Let's not insert here, we'll insert via init script.
