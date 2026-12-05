#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VID = sys.argv[1] if len(sys.argv) > 1 else "out/video.mp4"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "out/final.mp4"
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "anoisesrc=c=pink:a=0.2:d=48,highpass=f=200,lowpass=f=3000,volume=0.07")                       # outdoor air bed
at(0, "sine=f=55:d=3,afade=in:d=0.3,afade=out:st=2.5:d=0.5,volume=0.25")                                 # tension swell under the count
for k in range(10): at(int(k * 280), "sine=f=1400:d=0.03,afade=out:d=0.03,volume=0.10")                 # counter ticks
at(13700, "sine=f=70:d=6.5,afade=in:d=1.5,afade=out:st=5.5:d=1,volume=0.35")                             # heat build
at(20800, "anoisesrc=c=white:a=0.2:d=0.7,highpass=f=1500,afade=in:d=0.2,afade=out:st=0.3:d=0.4,volume=0.25")  # window cracks
for p in [24.0, 24.6, 25.2, 28.6]: at(int(p * 1000), "sine=f=660:d=0.12,afade=out:d=0.12,volume=0.25")    # bars
at(36000, "sine=f=48:d=1.6,afade=out:st=0.4:d=1.2,volume=0.9")                                          # 117 hit
at(41800, "anoisesrc=c=brown:a=0.6:d=0.25,lowpass=f=600,afade=out:d=0.25,volume=0.6")                    # door
at(42800, "sine=f=1046:d=0.5,afade=out:d=0.5,volume=0.3")                                               # check ding
for p in [3.7, 8.3, 20.6, 23.3, 31.3, 38.0]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.25")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1.5[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("done", len(S))
