# app/session.py

class InterviewSession:
    def __init__(self):
        self.started = False
        self.current_question_index = 0
        self.questions = [
            "Tell me about yourself.",
            "What are your strengths?",
            "Why do you want this AI internship?",
            "Explain one AI project you built."
        ]
        self.completed = False

    def start(self):
        if self.started:
            return None  # prevent restarting intro

        self.started = True
        return "Welcome to your AI interview. Let's begin."

    def next_question(self):
        if self.current_question_index >= len(self.questions):
            self.completed = True
            return "Thank you for attending the interview. Based on your answers, our team will connect with you."

        question = self.questions[self.current_question_index]
        self.current_question_index += 1
        return question