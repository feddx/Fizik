"""Word-level timestamps for a VO file -> JSON. python3 words.py in.mp3 out.json"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8")
import subprocess, numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
segs, _ = m.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, beam_size=5)
words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
json.dump(words, open(sys.argv[2], "w"), indent=0)
print(" ".join(f"{x['w']}@{x['s']}" for x in words))
