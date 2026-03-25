import re
import random

def get_chatbot_response(user_message, student_context):
    """
    A foundational rule-based AI chatbot logic.
    In a full production scenario, this hooks into an LLM (like OpenAI/Gemini) 
    passing `student_context` as part of the system prompt.
    """
    msg = user_message.lower()
    
    # Check context
    category = student_context.get('category', 'Average Performer')
    score = student_context.get('score', 0)
    
    # Pattern Matching
    if re.search(r"improve.*performance", msg) or re.search(r"how to improve", msg):
        if category == "Needs Improvement":
            return "Based on your current performance, I strongly recommend attending remedial classes, focusing heavily on past assignments, and ensuring your attendance stays above 80%. Small consistent efforts will raise your score above your current {:.1f}%.".format(score)
        elif category == "Average Performer":
            return "You are doing okay. To move into the 'Good Performer' category, focus on scoring higher in your assignments and participating more actively in class."
        else:
            return "You're already doing great! To maintain this, try helping peers or taking on advanced supplementary materials."
            
    elif "python" in msg:
        return "For Python, I suggest focusing on core concepts first: Data Structures (Lists, Dictionaries), Loops, and Functions. Then move to Object-Oriented Programming. Have you checked the 'Study Materials' section for Python notes?"
        
    elif "what is ai" in msg or "artificial intelligence" in msg:
        return "AI (Artificial Intelligence) in this system is used to dynamically analyze your academic data—like exam scores, assignments, and attendance—to accurately predict your performance category and provide proactive recommendations!"
        
    elif "study techniques" in msg or "how to study" in msg:
        techniques = [
            "The Pomodoro Technique (25 mins study, 5 mins break) helps maintain focus.",
            "Active Recall: Test yourself instead of just re-reading notes.",
            "Spaced Repetition: Review materials over increasing intervals of time.",
            "Feynman Technique: Try explaining the concept simply as if teaching a beginner."
        ]
        return random.choice(techniques) + " Which one would you like to hear more about?"
        
    elif "hello" in msg or "hi" in msg:
        return "Hello there! I am your AI Study Guide. How can I assist your learning today?"
        
    elif "attendance" in msg:
        return "Attendance accounts for 20% of your AI performance score! Make sure you don't miss classes."
        
    else:
        return "That's a very interesting question. To better prepare for your exams, I recommend referring to the textbooks provided in the Study Materials section, or discussing this specific topic directly with your professor."
