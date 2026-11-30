#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free)."""
import subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
at(0, "anoisesrc=c=pink:a=0.35:d=3.6,bandpass=f=900:w=700,tremolo=f=3:d=0.4,afade=in:d=0.2,afade=out:st=3.1:d=0.5,volume=0.4")   # swirl
at(2600, "anoisesrc=c=brown:a=0.5:d=1.0,lowpass=f=700,afade=in:d=0.3,afade=out:st=0.6:d=0.4,volume=0.5")                     # river rush
at(7980, "sine=f=330:d=0.25,afade=out:d=0.25,volume=0.4")                                                                       # NOPE buzz
at(8900, "anoisesrc=c=white:a=0.3:d=0.9,bandpass=f=2500:w=2000,afade=in:d=0.3,afade=out:st=0.5:d=0.4,volume=0.35")           # tilt whoosh
at(20800, "anoisesrc=c=pink:a=0.3:d=0.8,bandpass=f=1500:w=1200,afade=in:d=0.4,afade=out:st=0.4:d=0.4,volume=0.3")            # dive to floor
at(25600, "sine=f=1046:d=0.4,afade=out:d=0.4,volume=0.3")                                                                       # push wins
at(27400, "anoisesrc=c=pink:a=0.25:d=8,bandpass=f=600:w=400,tremolo=f=1.4:d=0.5,afade=in:d=1,afade=out:st=7:d=1,volume=0.3")  # loop flow
at(38000, "anoisesrc=c=brown:a=0.5:d=7,lowpass=f=600,afade=in:d=1.5,afade=out:st=6:d=1,volume=0.35")                          # river
at(42500, "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
at(49000, "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.3")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/video.mp4", "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "out/final.mp4"], check=True)
print("done", len(S))
