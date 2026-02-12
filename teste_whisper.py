import os
import whisper
from pathlib import Path

# Diz explicitamente onde está o ffmpeg
os.environ["PATH"] += os.pathsep + r"C:\Users\JoseVitorinoQuintas\ffmpeg\ffmpeg-8.0.1-essentials_build\bin"

model = whisper.load_model("medium")

audio = Path("2.mp3")

result = model.transcribe(
    str(audio),
    language="pt",
    verbose=False
)

print(result["text"])
