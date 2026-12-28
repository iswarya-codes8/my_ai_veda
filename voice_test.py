import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

engine.say("Hello buddy. I am VEDA. My voice is working.")
engine.runAndWait()