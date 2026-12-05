#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VID = sys.argv[1] if len(sys.argv) > 1 else "out/video.mp4"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "out/final.mp4"
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "anoisesrc=c=brown:a=0.3:d=51,lowpass=f=500,volume=0.12")                                       # road rumble bed
at(200, "sine=f=1200:d=0.15,afade=out:d=0.15,volume=0.15")                                               # brake-light blip
for p in [13.0, 16.1, 18.4]: at(int(p * 1000), "anoisesrc=c=pink:a=0.3:d=0.5,highpass=f=800,lowpass=f=3000,afade=in:d=0.05,afade=out:st=0.1:d=0.4,volume=0.25")  # brake hiss
at(21600, "sine=f=50:d=1.2,afade=out:st=0.3:d=0.9,volume=0.7")                                           # full stop
at(26700, "anoisesrc=c=white:a=0.3:d=0.8,highpass=f=1500,afade=in:d=0.3,afade=out:st=0.4:d=0.4,volume=0.25")  # backward whoosh
at(42000, "sine=f=1046:d=0.5,afade=out:d=0.5,volume=0.3")                                               # -40% ding
for p in [5.0, 10.4, 23.0, 34.2, 44.3]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.25")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1.5[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("done", len(S))
