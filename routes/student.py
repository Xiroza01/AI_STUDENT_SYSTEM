from flask import Blueprint, render_template, g
from .auth import login_required, student_required
from database import get_db
from ai_engine.performance import calculate_performance, get_student_trend

bp = Blueprint('student', __name__, url_prefix='/student')

@bp.route('/dashboard')
@login_required
@student_required
def dashboard():
    db = get_db()
    
    # Get student profile
    student = db.execute(
        'SELECT * FROM students WHERE user_id = ?', (g.user['id'],)
    ).fetchone()
    
    if not student:
        # If student account exists but admin hasn't linked a profile
        return render_template('student/dashboard.html', ai_data=None, student=None)
        
    # Get academic records for trend
    records = db.execute(
        'SELECT * FROM academic_records WHERE student_id = ? ORDER BY id ASC',
        (student['id'],)
    ).fetchall()
    
    if records:
        latest = records[-1]
        ai_data = calculate_performance(
            latest['exam_score'], 
            latest['assignment_score'], 
            latest['attendance_percentage']
        )
        ai_data['attendance'] = latest['attendance_percentage']
        trend_data = get_student_trend(records)
    else:
        ai_data = None
        trend_data = {"labels": [], "data": []}
        
    return render_template('student/dashboard.html', 
                           student=student, 
                           ai_data=ai_data, 
                           trend=trend_data)
