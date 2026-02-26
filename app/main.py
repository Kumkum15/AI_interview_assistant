from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uuid
from app.services.openai_service import text_to_speech, generate_ai_ml_question

app = FastAPI()
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

current_question_number = 0
current_question = ""
conversation_context = []


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.post("/start")
def start_interview():
    global current_question_number, current_question, conversation_context

    current_question_number = 1
    conversation_context = []

    intro_text = (
        "Hello. I am your AI interview assistant. "
        "Please keep your camera on. "
        "We will now begin your AI ML intern interview. "
    )

    current_question = generate_ai_ml_question()

    full_text = intro_text + "First question. " + current_question

    filename = f"audio_{uuid.uuid4().hex}.mp3"
    filepath = f"frontend/{filename}"
    text_to_speech(full_text, filepath)

    return {
        "audio": f"/frontend/{filename}",
        "finished": False
    }


@app.post("/answer")
def submit_answer(user_answer: dict):
    global current_question_number, current_question, conversation_context

    transcript = user_answer.get("answer", "").strip()

    # If unclear → repeat same question
    if len(transcript) < 5:
        filename = f"audio_{uuid.uuid4().hex}.mp3"
        filepath = f"frontend/{filename}"

        text_to_speech(
            "Your audio was unclear. Let me repeat the question. " + current_question,
            filepath
        )

        return {
            "repeat": True,
            "audio": f"/frontend/{filename}",
            "finished": False
        }

    # Save answer
    conversation_context.append({
        "question": current_question,
        "answer": transcript
    })

    current_question_number += 1

    # If completed 10 questions
    if current_question_number > 10:
        final_text = (
            "Thank you for completing the interview. "
            "Based on your responses, our team will connect with you soon."
        )

        filename = f"audio_{uuid.uuid4().hex}.mp3"
        filepath = f"frontend/{filename}"
        text_to_speech(final_text, filepath)

        return {
            "finished": True,
            "audio": f"/frontend/{filename}"
        }

    # Generate next question
    current_question = generate_ai_ml_question(context=conversation_context)

    filename = f"audio_{uuid.uuid4().hex}.mp3"
    filepath = f"frontend/{filename}"
    text_to_speech(current_question, filepath)

    return {
        "repeat": False,
        "finished": False,
        "audio": f"/frontend/{filename}"
    }