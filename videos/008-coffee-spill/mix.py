#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free). Step thumps follow the walk speed used in anim.html."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ws(t):
    for a, b, v in [(0, 2.02, 1.6), (11.0, 14.2, .7), (14.2, 19.0, 1.6), (34.5, 45.5, .5)]:
        if a <= t < b: return v
    return 0
S, t, ph = [], 0.0, 0.0
import math
nxt = math.pi
while t < 51:
    ph += ws(t) * 2 * math.pi * 1.8 / 60; t += 1 / 60
    if ph >= nxt:
        nxt += math.pi; ms = int(t * 1000)
        S.append(f"sine=f=110:d=0.09,afade=out:d=0.09,adelay={ms}|{ms},volume=0.35")
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "anoisesrc=c=brown:a=0.4:d=2.0,bandpass=f=350:w=250,afade=in:d=0.2,afade=out:st=1.6:d=0.4,volume=0.6")   # slosh build
at(2020, "sine=f=1800:d=0.18,afade=out:d=0.18,volume=0.35")                                                       # freeze ping
at(4400, "anoisesrc=c=pink:a=0.3:d=1.2,bandpass=f=1500:w=1200,afade=in:d=0.6,afade=out:st=0.8:d=0.4,volume=0.35") # dive into cup
for p in [19.9, 21.5, 23.1, 24.6, 25.6]:
    at(int(p * 1000), "sine=f=220:d=0.15,afade=out:d=0.15,volume=0.5")                                            # push
at(26820, "anoisesrc=c=brown:a=0.9:d=0.5,lowpass=f=900,afade=out:d=0.5,volume=0.9")                               # spill splash
for p in [28.3, 35.82, 37.9, 39.76, 45.9]:
    at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S))
F += "".join(f"[s{i}]" for i in range(len(S))) + f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];"
F += "[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/video.mp4", "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/final.mp4"], check=True)
print("done", len(S), "sfx")
