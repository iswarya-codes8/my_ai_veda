import ollama
import edge_tts
import asyncio
import numpy as np
import random
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont
from moviepy import VideoClip, AudioFileClip

# Video settings
W, H = 720, 1280
FPS = 20

# Enter topic
topic = input("Hlo buddy: Enter a video topic: ")

# Generate AI narration
response = ollama.chat(
    model="llama3.2:3b",
    messages=[{
        "role": "user",
        "content": (
            f"Write a 30-second spoken narration about {topic}. "
            "Use simple English. No headings or instructions."
        )
    }]
)

script = response["message"]["content"].strip()

print("\nGenerated narration:")
print(script)

# Generate voice
async def generate_voice():
    voice = edge_tts.Communicate(
        script,
        "en-US-AriaNeural"
    )
    await voice.save("shorts_voice.mp3")

asyncio.run(generate_voice())

print("Voice generated successfully!")

# Load audio
audio = AudioFileClip("shorts_voice.mp3")
duration = audio.duration

# Create stars
random.seed(10)

stars = [
    (
        random.randint(0, W),
        random.randint(0, H),
        random.randint(1, 3)
    )
    for _ in range(150)
]

# Load fonts
try:
    font = ImageFont.truetype("arial.ttf", 46)
except OSError:
    font = ImageFont.load_default()

# Divide narration into small subtitles
words = script.split()
chunks = [
    " ".join(words[i:i+5])
    for i in range(0, len(words), 5)
]

if not chunks:
    chunks = ["Welcome buddy!"]

# Create animated frames
def make_frame(t):
    image = Image.new("RGB", (W, H), (8, 10, 35))
    draw = ImageDraw.Draw(image)

    # Animated stars
    for x, y, r in stars:
        new_y = (y + t * 35) % H

        brightness = int(
            180 + 75 * math.sin(t * 3 + x)
        )

        draw.ellipse(
            (x-r, new_y-r, x+r, new_y+r),
            fill=(brightness, brightness, 255)
        )

    # Select current subtitle
    index = min(
        int(t / duration * len(chunks)),
        len(chunks) - 1
    )

    current_text = chunks[index]

    wrapped = textwrap.fill(current_text, width=19)

    # Animated text position
    y = int(H * 0.45 + 12 * math.sin(t * 3))

    bbox = draw.multiline_textbbox(
        (0, 0), wrapped, font=font, align="center"
    )

    text_width = bbox[2] - bbox[0]
    x = (W - text_width) // 2

    # Text background
    draw.rounded_rectangle(
        (25, y-25, W-25, y+180),
        radius=25,
        fill=(25, 30, 65)
    )

    # Animated subtitle
    draw.multiline_text(
        (x, y),
        wrapped,
        font=font,
        fill=(255, 220, 70),
        align="center",
        spacing=10
    )

    return np.array(image)

# Create video
video = VideoClip(
    make_frame,
    duration=duration
)

video = video.with_audio(audio)

# Export video
print("Creating your video...")

video.write_videofile(
    "animated_short.mp4",
    fps=FPS,
    codec="libx264",
    audio_codec="aac"
)

# Close only after export
video.close()
audio.close()

print("Video created successfully!")