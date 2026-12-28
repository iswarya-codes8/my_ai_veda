import asyncio
import edge_tts
import pygame

async def speak():
    voice = "te-IN-ShrutiNeural"
    text = "హలో! ఎలా ఉన్నావు? ఈ రోజు ఏం చేస్తున్నావు?"

    await edge_tts.Communicate(
        text, voice, rate="-5%"
    ).save("telugu.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("telugu.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

asyncio.run(speak())