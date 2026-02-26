from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def speech_to_text(file_path: str):
    with open(file_path, "rb") as audio:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio
        )
    return transcript.text


def text_to_speech(text: str, output_path: str):
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=text
    )

    with open(output_path, "wb") as f:
        f.write(response.content)


def generate_ai_ml_question(context=None):
    prompt = f"""
    You are an AI interviewer conducting an interview for an AI/ML Intern position.

    Rules:
    - Donot repeat hello twice in the beginning. One time it is already saying. so immediately start with the interview's first question. Say for example, to begin with can u tell me about yourself and all.
    - You can ask 2 to 3 personal questions like tell me about yourself, tell about your projects and so on at the start. then you can start with AI/ML questions. 
    - Ask only AI/ML related questions.
    - Ask AI questions and ML questions equally.
    - Intern level difficulty.
    - No repeated questions.
    - One question only.
    - After the user answers each question before asking next question take a moment to address the user properly and then move on to the next question. Say like okay so let us move on to the next question or llike that's great let's move on to the next question and so on properly. 
    Previous context: {context}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def evaluate_answer(question, transcript):
    prompt = f"""
    Evaluate this AI/ML intern answer.

    Question: {question}
    Answer: {transcript}

    Provide:
    - Clarity (0-10)
    - Technical accuracy (0-10)
    - Concept understanding (0-10)
    - Overall score
    - Short feedback
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content