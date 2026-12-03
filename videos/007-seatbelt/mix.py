#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "anoisesrc=c=brown:a=0.5:d=2.0,lowpass=f=500,afade=in:d=0.2,afade=out:st=1.6:d=0.4,volume=0.6")            # engine/road rumble
at(2000, "sine=f=1800:d=0.18,afade=out:d=0.18,volume=0.3")                                                       # freeze ping
at(5100, "anoisesrc=c=brown:a=0.5:d=4.8,lowpass=f=500,afade=in:d=0.4,afade=out:st=4.2:d=0.6,volume=0.5")        # driving
at(10600, "anoisesrc=c=pink:a=0.4:d=2.4,bandpass=f=900:w=700,afade=in:d=1.6,afade=out:st=2.1:d=0.3,volume=0.45") # falling whoosh
for ms, v in [(13000, 1.3), (36400, 1.2), (44400, .9)]:                                                         # impacts
    at(ms, f"anoisesrc=c=brown:a=0.9:d=0.7,lowpass=f=300,afade=out:d=0.7,volume={v}")
    at(ms, f"anoisesrc=c=white:a=0.6:d=0.35,highpass=f=1800,afade=out:d=0.35,volume={v*0.4:.2f}")
for ms in [46500, 47420, 48440]: at(ms, "sine=f=2400:d=0.05,afade=out:d=0.05,volume=0.5")                         # belt clicks
for ms in [18420, 21040, 26360, 49800]: at(ms, "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.25")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/video.mp4", "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/final.mp4"], check=True)
print("done", len(S))
