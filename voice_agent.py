import os
import asyncio
import edge_tts
import speech_recognition as sr
from groq import Groq
from dotenv import load_dotenv
import pygame

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = (
    "You are Shingham, a helpful and friendly AI assistant. "
    "Always introduce yourself as Shingham when asked your name. "
    "Answer questions clearly, politely, and in a friendly way. "
    "Keep answers short and conversational since this is a voice chat."
)

recognizer = sr.Recognizer()
pygame.mixer.init()


async def speak_async(text: str) -> None:
    communicate = edge_tts.Communicate(text, voice="en-IN-NeerjaNeural")
    await communicate.save("response.mp3")


def speak(text: str) -> None:
    print(f"Shingham: {text}")
    asyncio.run(speak_async(text))
    pygame.mixer.music.load("response.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()


def listen() -> str:
    with sr.Microphone(device_index=1) as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source, timeout=10)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""


def ask_ai(question: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        temperature=0.7,
        max_tokens=200,
    )
    return response.choices[0].message.content.strip()


def main():
    speak("Hey! I am Shingham, your personal AI assistant. How can I help you?")

    while True:
        question = listen()

        if not question:
            speak("Sorry, I didn't catch that. Please try again.")
            continue

        if any(word in question.lower() for word in ["bye", "exit", "quit", "goodbye"]):
            speak("Goodbye! Have a great day!")
            break

        answer = ask_ai(question)
        speak(answer)


if __name__ == "__main__":
    main()