import os
import whisper
from pathlib import Path

os.environ["PATH"] += os.pathsep + r"C:\Users\JoseVitorinoQuintas\ffmpeg\ffmpeg-8.0.1-essentials_build\bin"

model = whisper.load_model("medium")

audio = Path("2.mp3")

result = model.transcribe(
    str(audio),
    language="pt",
    verbose=False
)

for segment in result["segments"]:
    start = segment["start"]
    end = segment["end"]
    text = segment["text"]

    def ts(t):
        m = int(t // 60)
        s = int(t % 60)
        return f"{m:02d}:{s:02d}"

    print(f"[{ts(start)} – {ts(end)}] {text}")
