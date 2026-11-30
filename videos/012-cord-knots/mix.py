#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
for ms in range(0, 1500, 300): at(ms, "anoisesrc=c=pink:a=0.4:d=0.12,bandpass=f=1200:w=800,afade=out:d=0.12,volume=0.4")  # cord rattling in box
at(1580, "anoisesrc=c=white:a=0.7:d=0.15,highpass=f=1500,afade=out:d=0.15,volume=0.6")                                      # knot snaps tight
at(1600, "sine=f=1800:d=0.18,afade=out:d=0.18,volume=0.35")                                                                   # freeze ping
for ms in range(3600, 8800, 450): at(ms, "anoisesrc=c=pink:a=0.3:d=0.1,bandpass=f=1000:w=700,afade=out:d=0.1,volume=0.25")  # lab tumbling
at(13400, "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
at(17340, "sine=f=1046:d=0.3,afade=out:d=0.3,volume=0.3")                                                                     # loose end highlight
for i in range(10): ms = int((21.6 + i * 0.46) * 1000); at(ms, "sine=f=660:d=0.06,afade=out:d=0.06,volume=0.25")              # crossings tick
at(27000, "anoisesrc=c=pink:a=0.3:d=1.0,bandpass=f=1500:w=1200,afade=in:d=0.3,afade=out:st=0.6:d=0.4,volume=0.3")
at(33300, "sine=f=1046:d=0.4,afade=out:d=0.4,volume=0.3")
for p in [36.5, 43.2, 43.68, 44.8]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/video.mp4", "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/final.mp4"], check=True)
print("done", len(S))
