def analyze_performance(marks, attendance):
    if marks >= 75 and attendance >= 75:
        return "Excellent 🏆"
    elif marks >= 50 and attendance >= 60:
        return "Average 👍"
    else:
        return "Needs Guidance 📚"
