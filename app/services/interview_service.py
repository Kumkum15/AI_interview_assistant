from app.services.openai_service import generate_question, evaluate_answer

def process_interview(question, transcript):
    evaluation = evaluate_answer(question, transcript)

    next_question = generate_question(context=transcript)

    return evaluation, next_question