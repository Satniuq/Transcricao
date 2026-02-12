import os
import whisper
from pathlib import Path

# garantir ffmpeg
os.environ["PATH"] += os.pathsep + r"C:\Users\JoseVitorinoQuintas\ffmpeg\ffmpeg-8.0.1-essentials_build\bin"

# carregar modelo
model = whisper.load_model("medium")

# ficheiro de áudio (pode ter 2h sem problema)
audio = Path("1 - Nuno Sérgio Vasconcelos Lameiras.mp3")

# pasta de saída
output_dir = Path("transcricoes")
output_dir.mkdir(exist_ok=True)

output_file = output_dir / f"{audio.stem}.txt"

result = model.transcribe(
    str(audio),
    language="pt",
    verbose=False
)

def ts(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"

with output_file.open("w", encoding="utf-8") as f:
    for seg in result["segments"]:
        f.write(f"[{ts(seg['start'])} – {ts(seg['end'])}] {seg['text'].strip()}\n")

print(f"✅ Transcrição concluída: {output_file}")
