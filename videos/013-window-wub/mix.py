#!/usr/bin/env python3
"""VO + synthesized SFX -> out/final.mp4 (free). Wub thumps match WUBS in anim.html."""
import subprocess, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VID = sys.argv[1] if len(sys.argv) > 1 else "out/video.mp4"
OUTF = sys.argv[2] if len(sys.argv) > 2 else "out/final.mp4"
S = []
def at(ms, chain): S.append(f"{chain},adelay={ms}|{ms}")
S.append("anoisesrc=c=pink:a=0.35:d=53,highpass=f=120,lowpass=f=1800,volume=0.18")                                  # highway wind bed
# realistic buffeting: low wind-pressure thumps (filtered noise + sub), soft at first, full on the 3 visual pulses
def wub(ms, vol):
    at(ms, f"anoisesrc=c=brown:a=0.9:d=0.55,lowpass=f=170,afade=in:d=0.07,afade=out:st=0.12:d=0.43,volume={vol}")
    at(ms, f"sine=f=42:d=0.5,afade=in:d=0.06,afade=out:st=0.1:d=0.4,volume={vol * 0.9:.2f}")
for t0, v in [(0.70, .5), (1.40, .6), (2.10, .7), (2.80, .8), (3.45, .9), (4.14, 1.4), (4.98, 1.5), (5.80, 1.6)]: wub(int(t0 * 1000), v)
at(20200, "anoisesrc=c=brown:a=0.6:d=0.4,lowpass=f=400,afade=out:d=0.4,volume=0.7")                                  # puff in
at(29400, "sine=f=50:d=2.1,tremolo=f=10:d=0.9,afade=in:d=0.2,afade=out:st=1.7:d=0.4,volume=0.8")                      # 20/s beat (stylised)
at(41200, "anoisesrc=c=white:a=0.3:d=0.8,highpass=f=1500,afade=in:d=0.3,afade=out:st=0.4:d=0.4,volume=0.35")          # window cracks open
at(45840, "sine=f=1046:d=0.5,afade=out:d=0.5,volume=0.3")                                                             # calm ding
at(47000, "sine=f=36:d=3.5,tremolo=f=2:d=0.9,afade=in:d=0.3,afade=out:st=2.8:d=0.7,volume=1.0")                       # deeper SUV boom
for p in [6.7, 11.3, 16.8, 31.6, 40.3]: at(int(p * 1000), "sine=f=880:d=0.08,afade=out:d=0.08,volume=0.25")
F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,volume=0:enable='between(t,3.9,6.55)',apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
open("out/afc.txt", "w").write(F)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("done", len(S))
