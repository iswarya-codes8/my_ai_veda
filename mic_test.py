import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Listening buddy...")
    r.adjust_for_ambient_noise(source, duration=1)
    audio = r.listen(source, timeout=10, phrase_time_limit=10)

try:
    text = r.recognize_google(audio)
    print("Hlo buddy:", text)
except Exception as e:
    print("Error:", e)