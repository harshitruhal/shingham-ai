import os
import pyttsx3
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

engine = pyttsx3.init()
engine.setProperty("rate", 170)  # speaking speed

SYSTEM_PROMPT = (
    "You are Shingham, a helpful and friendly AI assistant. "
    "Always introduce yourself as Shingham when asked your name. "
    "Answer questions clearly, politely, and in a friendly way."
)

def speak(text: str) -> None:
    engine.say(text)
    engine.runAndWait()

def ask_ai(question: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        temperature=0.7,
        max_tokens=800,
    )
    answer = response.choices[0].message.content.strip()
    speak(answer)
    return answer