import ollama
import json
import os
import asyncio
import edge_tts
import pygame
import speech_recognition as sr

FILE = "veda_memory.json"

messages = []

if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as f:
        messages = json.load(f)

system = {
    "role": "system",
    "content": (
        "You are VEDA, a friendly personal AI assistant. "
        "Give short, natural answers in 2 or 3 sentences. "
        "Reply in Telugu when asked in Telugu, "
        "and English when asked in English."
    ) 
}

async def speak(text):
    telugu = any('\u0c00' <= c <= '\u0c7f' for c in text)

    voice = (
        "te-IN-ShrutiNeural" if telugu
        else "en-IN-NeerjaNeural"
    )

    await edge_tts.Communicate(
        text, voice, rate="-5%"
    ).save("veda_voice.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("veda_voice.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.quit()


def say(text):
    asyncio.run(speak(text))


r = sr.Recognizer()
language = "te_IN"

print("VEDA is ready!")
say("Hello buddy! I am VEDA.")

while True:
    try:
        with sr.Microphone() as source:
            print("Hlo buddy, I am listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            r.pause_threshold=3.0
            r.non_speaking_duration=1.0
            audio = r.listen(
                source, timeout=5, phrase_time_limit=10
            )

        try:
             user = r.recognize_google(audio, language="en-IN")
        except sr.UnknownValueError:
            user = r.recognize_google(audio, language="te-IN")
        print("Hlo buddy:", user)

        if user.lower() in ["exit", "stop", "goodbye"]:
            say("Goodbye buddy!")
            break

        if user.lower() == "telugu mode":
            language = "te-IN"
            say("తెలుగు మోడ్ ప్రారంభమైంది.")
            continue

        if user.lower() == "english mode":
            language = "en-IN"
            say("English mode is ready.")
            continue

        messages.append({"role": "user", "content": user})

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[system] + messages[-6:],
            options={
                "num_thread": 2,
                "num_predict": 150,
                "num_ctx": 1024
            }
        )

        reply = response["message"]["content"]
        print("VEDA:", reply)

        messages.append({
            "role": "assistant",
            "content": reply
        })

        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(messages, f, indent=4, ensure_ascii=False)

        say(reply)

    except sr.WaitTimeoutError:
        print("Waiting for your voice...")

    except sr.UnknownValueError:
        print("Please speak again.")

    except Exception as e:
        print("Error:", e)
        break