import numpy as np
import math
from PIL import Image, ImageDraw
from moviepy import VideoClip, AudioFileClip

W, H = 720, 1280

audio = AudioFileClip("shorts_voice.mp3")
duration = audio.duration

def make_frame(t):
    img = Image.new("RGB", (W, H), (30, 40, 80))
    d = ImageDraw.Draw(img)

    # Moving background circles
    for i in range(15):
        x = (i * 83 + int(t * 30)) % W
        y = (i * 117) % H
        d.ellipse((x, y, x+12, y+12), fill="white")

    # Character movement
    move = int(8 * math.sin(t * 3))

    # Body
    d.rounded_rectangle(
        (260, 580+move, 460, 850+move),
        radius=40, fill="royalblue"
    )

    # Hands
    hand = int(45 * math.sin(t * 4))

    d.line(
        (270, 620+move, 180, 720+hand),
        fill="peachpuff", width=35
    )

    d.line(
        (450, 620+move, 540, 720-hand),
        fill="peachpuff", width=35
    )

    # Legs
    d.line((310, 830, 290, 1000),
           fill="black", width=40)

    d.line((410, 830, 430, 1000),
           fill="black", width=40)

    # Head
    d.ellipse(
        (235, 330+move, 485, 590+move),
        fill="peachpuff"
    )

    # Hair
    d.pieslice(
        (230, 300+move, 490, 470+move),
        180, 360, fill="black"
    )

    # Blinking eyes
    if t % 3 < 0.15:
        d.line((285, 450+move, 330, 450+move),
               fill="black", width=5)

        d.line((390, 450+move, 435, 450+move),
               fill="black", width=5)
    else:
        d.ellipse((285, 420+move, 330, 470+move),
                  fill="white")

        d.ellipse((390, 420+move, 435, 470+move),
                  fill="white")

        d.ellipse((300, 435+move, 320, 460+move),
                  fill="black")

        d.ellipse((405, 435+move, 425, 460+move),
                  fill="black")

    # Moving mouth
    mouth = int(15 + 12 * abs(math.sin(t * 8)))

    d.ellipse(
        (325, 505+move, 395, 505+move+mouth),
        fill="darkred"
    )

    return np.array(img)

video = VideoClip(make_frame, duration=duration)
video = video.with_audio(audio)

video.write_videofile(
    "talking_character.mp4",
    fps=20,
    codec="libx264",
    audio_codec="aac"
)

video.close()
audio.close()

print("Character animation created successfully!")