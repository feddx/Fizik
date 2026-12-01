#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free). Snap times match anim.html."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sys
VID = sys.argv[1] if len(sys.argv) > 1 else "out/video.mp4"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "out/final.mp4"
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
snap = "anoisesrc=c=white:a=0.9:d=0.12,highpass=f=1800,afade=out:d=0.12,volume={v}"
at(0, "anoisesrc=c=pink:a=0.3:d=1.3,bandpass=f=700:w=500,afade=in:d=0.8,afade=out:st=1.1:d=0.2,volume=0.4")   # creak while bending
for ms, v in [(1300, 1.0), (3880, .8), (5340, .8), (16680, 1.0), (24920, .8), (25140, .8), (37500, 1.0)]:
    at(ms, snap.format(v=v))
at(2980, "sine=f=1800:d=0.18,afade=out:d=0.18,volume=0.35")                                                       # freeze ping
at(10300, "anoisesrc=c=white:a=0.3:d=1.1,bandpass=f=3000:w=2500,afade=in:d=0.2,afade=out:st=0.7:d=0.4,volume=0.4") # rewind
at(14800, "sine=f=180:d=0.4,afade=out:d=0.4,volume=0.5")                                                          # bow twang
at(17200, "anoisesrc=c=pink:a=0.4:d=7.5,bandpass=f=1200:w=900,afade=in:d=1,afade=out:st=7:d=0.5,volume=0.25")    # wave travel hum
at(31600, "anoisesrc=c=brown:a=0.4:d=2.2,bandpass=f=400:w=300,afade=in:d=0.3,afade=out:st=1.8:d=0.4,volume=0.45") # twist creak
at(43400, "sine=f=1046:d=0.5,afade=out:d=0.5,volume=0.3")                                                         # success ding
for p in [3.9, 6.8, 26.2, 27.4, 45.0]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("done", len(S))
