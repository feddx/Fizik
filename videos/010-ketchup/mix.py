#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "sine=f=140:d=2.6,tremolo=f=16:d=0.6,afade=in:d=0.1,afade=out:st=2.3:d=0.3,volume=0.25")           # trembling dome
at(2600, "anoisesrc=c=brown:a=0.9:d=0.6,lowpass=f=500,afade=out:d=0.6,volume=0.9")                        # SWITCH glop
at(3500, "anoisesrc=c=pink:a=0.3:d=1.2,bandpass=f=1500:w=1200,afade=in:d=0.6,afade=out:st=0.8:d=0.4,volume=0.35")  # dive in
at(10200, "sine=f=500:d=2.6,afade=in:d=0.3,afade=out:st=2.2:d=0.4,volume=0.12")                           # gauge strain
at(18600, "anoisesrc=c=white:a=0.6:d=0.3,highpass=f=1500,afade=out:d=0.3,volume=0.5")                     # links snap
at(27820, "anoisesrc=c=brown:a=0.9:d=0.8,lowpass=f=450,afade=out:d=0.8,volume=1.0")                       # flood
for ms in [29800, 30150, 30500, 30850]: at(ms, "sine=f=200:d=0.08,afade=out:d=0.08,volume=0.6")            # shake thumps
at(34500, "sine=f=660:d=1.5,afade=in:d=0.6,afade=out:st=1.0:d=0.5,volume=0.12")                           # rebuild shimmer
for p in [41.0, 41.66, 42.36, 43.5]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/video.mp4", "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/final.mp4"], check=True)
print("done", len(S))
