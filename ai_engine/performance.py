def calculate_performance(exam_score, assignment_score, attendance):
    """
    Calculates the overall performance score and categorizes the student.
    Weights:
    - Exam: 50%
    - Assignments: 30%
    - Attendance: 20%
    """
    try:
        exam = float(exam_score)
        assignment = float(assignment_score)
        att = float(attendance)
    except (ValueError, TypeError):
        return {
            "score": 0.0,
            "category": "Needs Improvement",
            "insights": "Invalid data provided for analysis."
        }

    overall_score = (exam * 0.50) + (assignment * 0.30) + (att * 0.20)
    
    if overall_score >= 75.0:
        category = "Good Performance"
        insights = "Excellent work. Keep maintaining this consistency."
        color_theme = "rgba(16, 185, 129, 1)" # Emerald
    elif overall_score >= 50.0:
        category = "Average Performance"
        insights = "Fair performance. Focus on improving exam scores and completing assignments on time."
        color_theme = "rgba(245, 158, 11, 1)" # Amber
    else:
        category = "Needs Improvement"
        insights = "Critical attention needed. Please consult with your mentors and review study materials."
        color_theme = "rgba(239, 68, 68, 1)" # Red

    return {
        "score": round(overall_score, 2),
        "category": category,
        "insights": insights,
        "color": color_theme
    }

def get_student_trend(academic_records):
    """
    Generates trend data for charts based on historical records.
    """
    if not academic_records:
        return {"labels": [], "data": []}
        
    labels = []
    data = []
    
    for record in academic_records:
        labels.append(record['term'])
        perf = calculate_performance(
            record['exam_score'], 
            record['assignment_score'], 
            record['attendance_percentage']
        )
        data.append(perf['score'])
        
    return {"labels": labels, "data": data}
