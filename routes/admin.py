from flask import Blueprint, render_template, request, redirect, url_for, flash
from .auth import login_required, admin_required
from database import get_db
import sqlite3
from ai_engine.performance import calculate_performance

bp = Blueprint('admin', __name__, url_prefix='/admin')

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    db = get_db()
    
    # Get total students
    total_students = db.execute('SELECT COUNT(*) FROM students').fetchone()[0]
    
    # Calculate System Performance Overview
    records = db.execute('''
        SELECT s.id, ar.exam_score, ar.assignment_score, ar.attendance_percentage
        FROM students s
        LEFT JOIN academic_records ar ON s.id = ar.student_id
        GROUP BY s.id
        HAVING max(ar.id)
    ''').fetchall()
    
    perf_counts = {"Good Performance": 0, "Average Performance": 0, "Needs Improvement": 0}
    for r in records:
        if r['exam_score'] is not None:
            perf = calculate_performance(r['exam_score'], r['assignment_score'], r['attendance_percentage'])
            if perf['category'] in perf_counts:
                perf_counts[perf['category']] += 1
                
    chart_data = [
        perf_counts['Good Performance'],
        perf_counts['Average Performance'],
        perf_counts['Needs Improvement']
    ]
    
    # Other stats placeholders for now
    total_materials = db.execute('SELECT COUNT(*) FROM materials').fetchone()[0]
    total_reports = total_students # Placeholder for reports generated
    
    return render_template('admin/dashboard.html', 
                           total_students=total_students,
                           total_materials=total_materials,
                           total_reports=total_reports,
                           chart_data=chart_data)

@bp.route('/students', methods=('GET', 'POST'))
@login_required
@admin_required
def manage_students():
    db = get_db()
    
    if request.method == 'POST':
        user_id = request.form.get('user_id')
        new_username = request.form.get('new_username')
        new_password = request.form.get('new_password')
        
        name = request.form['name']
        enrollment_number = request.form['enrollment_number']
        course = request.form['course']
        subjects = request.form['subjects'] # comma separated
        
        exam_score = request.form.get('exam_score', 0)
        assignment_score = request.form.get('assignment_score', 0)
        attendance_percentage = request.form.get('attendance_percentage', 0)
        term = request.form.get('term', 'Fall 2024')

        error = None
        
        if not user_id and not new_username:
            error = 'Must link to an existing user account or create a new one.'
            
        if error is None and new_username and new_password:
            from werkzeug.security import generate_password_hash
            try:
                cursor = db.execute(
                    "INSERT INTO users (username, password, role) VALUES (?, ?, 'student')",
                    (new_username, generate_password_hash(new_password))
                )
                user_id = cursor.lastrowid
            except sqlite3.IntegrityError:
                error = f"Username '{new_username}' is already taken."
            
        if error is None:
            try:
                # Insert Student basic info
                cursor = db.execute(
                    "INSERT INTO students (user_id, name, enrollment_number, course, subjects) VALUES (?, ?, ?, ?, ?)",
                    (user_id, name, enrollment_number, course, subjects)
                )
                student_id = cursor.lastrowid
                
                # Insert Initial Academic Record
                db.execute(
                    "INSERT INTO academic_records (student_id, exam_score, assignment_score, attendance_percentage, term) VALUES (?, ?, ?, ?, ?)",
                    (student_id, exam_score, assignment_score, attendance_percentage, term)
                )
                db.commit()
                flash("Student added successfully!")
                return redirect(url_for('admin.manage_students'))
            except sqlite3.IntegrityError:
                error = f"Enrollment number {enrollment_number} is already in use."
                
        flash(error)
        
    # GET method - fetch data
    students_query = """
        SELECT s.id, s.name, s.enrollment_number, s.course, u.username,
               ar.exam_score, ar.assignment_score, ar.attendance_percentage
        FROM students s
        JOIN users u ON s.user_id = u.id
        LEFT JOIN academic_records ar ON s.id = ar.student_id
        GROUP BY s.id
        ORDER BY s.id DESC
    """
    students = db.execute(students_query).fetchall()
    
    # Fetch student users who don't have a profile yet
    unlinked_users = db.execute("""
        SELECT id, username FROM users 
        WHERE role = 'student' 
        AND id NOT IN (SELECT user_id FROM students)
    """).fetchall()

    return render_template('admin/students.html', students=students, unlinked_users=unlinked_users)

@bp.route('/students/delete/<int:id>', methods=('POST',))
@login_required
@admin_required
def delete_student(id):
    db = get_db()
    db.execute('DELETE FROM academic_records WHERE student_id = ?', (id,))
    db.execute('DELETE FROM students WHERE id = ?', (id,))
    db.commit()
    return redirect(url_for('admin.manage_students'))
