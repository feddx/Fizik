#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VID = sys.argv[1] if len(sys.argv) > 1 else "out/video.mp4"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "out/final.mp4"
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
# microwave hum: low mains hum + fan noise, while the oven is "on"
for a, d in [(0, 33.2), (40.0, 7.9)]:
    at(int(a * 1000), f"sine=f=120:d={d},volume=0.10,afade=in:d=0.3,afade=out:st={d-0.5}:d=0.5")
    at(int(a * 1000), f"anoisesrc=c=pink:a=0.25:d={d},highpass=f=300,lowpass=f=2500,volume=0.10,afade=in:d=0.3,afade=out:st={d-0.5}:d=0.5")
at(19900, "anoisesrc=c=brown:a=0.8:d=0.45,lowpass=f=300,afade=out:st=0.1:d=0.35,volume=0.9")         # 'blasted' hit
at(43300, "anoisesrc=c=white:a=0.3:d=0.6,highpass=f=1200,afade=in:d=0.2,afade=out:st=0.25:d=0.35,volume=0.25")  # stir swish
for k in range(6): at(int((44.6 + k * 0.55) * 1000), "sine=f=1800:d=0.03,afade=out:d=0.03,volume=0.12")       # timer ticks
at(47950, "sine=f=2093:d=0.9,afade=out:d=0.9,volume=0.35")                                          # microwave ding
at(48250, "sine=f=2093:d=0.9,afade=out:d=0.9,volume=0.25")
for p in [5.0, 11.9, 23.5, 25.7, 33.0, 39.7]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.25")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1.5[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("done", len(S))
