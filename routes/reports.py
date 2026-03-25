from flask import Blueprint, render_template, g, abort
from routes.auth import login_required
from database import get_db
from ai_engine.performance import calculate_performance, get_student_trend

bp = Blueprint('reports', __name__)

@bp.route('/report/<int:student_id>')
@login_required
def view_report(student_id):
    db = get_db()
    
    # Check permissions: Admin can view any, student can view only theirs
    if g.user['role'] == 'student':
        student = db.execute('SELECT * FROM students WHERE user_id = ?', (g.user['id'],)).fetchone()
        if not student or student['id'] != student_id:
            abort(403)
    else:
        student = db.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
        if not student:
            abort(404)
            
    # Fetch academic records
    records = db.execute(
        'SELECT * FROM academic_records WHERE student_id = ? ORDER BY id ASC',
        (student_id,)
    ).fetchall()
    
    if not records:
        return "No academic records found to generate a report.", 404
        
    latest = records[-1]
    ai_data = calculate_performance(
        latest['exam_score'], 
        latest['assignment_score'], 
        latest['attendance_percentage']
    )
    
    # Generate behavior analysis text
    behavior_analysis = f"Student has maintained an attendance of {latest['attendance_percentage']}%. "
    if latest['attendance_percentage'] < 75:
        behavior_analysis += "Low attendance is negatively impacting the overall academic retention."
    elif latest['assignment_score'] < 60:
        behavior_analysis += "Homework and assignments are lagging behind the exam scores, indicating a lack of consistent study habit out of class."
    else:
        behavior_analysis += "Study habits show active participation and good assignment completion."
        
    recommendations = [
        "Review class notes consistently.",
        "Attempt practice tests before finals."
    ]
    if ai_data['category'] == 'Needs Improvement':
        recommendations.append("Join remedial classes for core subjects.")
        recommendations.append("Increase attendance to minimum 80%.")
    elif ai_data['category'] == 'Average Performance':
        recommendations.append("Focus on assignment quality.")
        
    trend_data = get_student_trend(records)
    
    return render_template(
        'report.html',
        student=student,
        latest=latest,
        ai_data=ai_data,
        behavior_analysis=behavior_analysis,
        recommendations=recommendations,
        trend=trend_data
    )
