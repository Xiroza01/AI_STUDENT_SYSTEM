from flask import Blueprint, render_template, request, g, jsonify
from routes.auth import login_required, student_required
from database import get_db
from ai_engine.chatbot import get_chatbot_response
from ai_engine.performance import calculate_performance

bp = Blueprint('chatbot', __name__, url_prefix='/chatbot')

@bp.route('/', methods=('GET',))
@login_required
@student_required
def chat_interface():
    return render_template('student/chatbot.html')

@bp.route('/ask', methods=('POST',))
@login_required
@student_required
def ask_chatbot():
    data = request.get_json()
    user_message = data.get('message', '')
    
    db = get_db()
    student = db.execute('SELECT * FROM students WHERE user_id = ?', (g.user['id'],)).fetchone()
    
    context = {}
    if student:
        records = db.execute(
            'SELECT * FROM academic_records WHERE student_id = ? ORDER BY id ASC',
            (student['id'],)
        ).fetchall()
        
        if records:
            latest = records[-1]
            perf = calculate_performance(
                latest['exam_score'], 
                latest['assignment_score'], 
                latest['attendance_percentage']
            )
            context = {
                'category': perf['category'],
                'score': perf['score']
            }
            
    response_msg = get_chatbot_response(user_message, context)
    return jsonify({"response": response_msg})
