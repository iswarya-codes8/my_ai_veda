import asyncio
import edge_tts

story = """
A tiny robot lands on a mysterious planet.
It discovers a glowing crystal.
Suddenly, the ground begins to shake.
The robot runs towards its spaceship.
"""

async def main():
    voice = edge_tts.Communicate(story, "en-US-GuyNeural")
    await voice.save("robot_voice.mp3")

asyncio.run(main())

print("Voice-over created successfully!")