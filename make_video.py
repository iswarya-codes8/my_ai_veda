import numpy as np
from moviepy import VideoClip, AudioFileClip
from PIL import Image, ImageDraw, ImageFont
import random
import math

W, H = 720, 1280

# Create stars
random.seed(10)
stars = [
    (random.randint(0, W),
     random.randint(0, H),
     random.randint(1, 3))
    for _ in range(250)
]

# Font settings
font = ImageFont.truetype("arialbd.ttf", 65)
small_font = ImageFont.truetype("arialbd.ttf", 35)

def make_frame(t):
    img = Image.new("RGB", (W, H), "#080820")
    draw = ImageDraw.Draw(img)

    # Moving stars
    for x, y, r in stars:
        new_y = (y + t * 20) % H
        draw.ellipse(
            (x, new_y, x+r, new_y+r),
            fill="white"
        )

    # Moving planet
    x = 360 + 100 * math.sin(t)
    y = 600 + 40 * math.cos(t)

    draw.ellipse(
        (x-100, y-100, x+100, y+100),
        fill="#7654CC"
    )

    # Planet ring
    draw.ellipse(
        (x-145, y-35, x+145, y+35),
        outline="gold",
        width=6
    )

    # Animated title
    title_y = 220 + 20 * math.sin(t * 2)

    draw.text(
        (W//2, title_y),
        "AMAZING",
        font=font,
        fill="yellow",
        anchor="mm"
    )

    draw.text(
        (W//2, title_y + 80),
        "SPACE FACTS",
        font=font,
        fill="white",
        anchor="mm"
    )

    draw.text(
        (W//2, 1050),
        "VEDA SPACE",
        font=small_font,
        fill="cyan",
        anchor="mm"
    )

    return np.array(img)

# Load voice
audio = AudioFileClip("shorts_voice.mp3")

# Create animated video
video = VideoClip(
    make_frame,
    duration=audio.duration
).with_audio(audio)

# Export video
video.write_videofile(
    "animated_short.mp4",
    fps=20,
    codec="libx264",
    audio_codec="aac"
)

video.close()
audio.close()

print("Animated video ready!")
# Export video
video.write_videofile(
    "caption_short.mp4",
    fps=20,
    codec="libx264",
    audio_codec="aac"
)

video.close()
audio.close()

print("Caption video ready!")