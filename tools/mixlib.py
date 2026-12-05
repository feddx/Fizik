"""Shared mixer: VO + synthesized SFX -> final.mp4. Each video's mix.py builds a list with at()/beep()/... and calls run()."""
import subprocess, os
S = []
def at(sec, chain): ms = int(sec * 1000); S.append(f"{chain},adelay={ms}|{ms}")
def beep(sec, f=880, d=.08, v=.25): at(sec, f"sine=f={f}:d={d},afade=out:d={d},volume={v}")
def ding(sec, f=1046, v=.3): at(sec, f"sine=f={f}:d=0.6,afade=out:d=0.6,volume={v}")
def thud(sec, v=.8): at(sec, f"sine=f=48:d=0.9,afade=out:st=0.2:d=0.7,volume={v}")
def swish(sec, v=.22): at(sec, f"anoisesrc=c=white:a=0.3:d=0.35,highpass=f=1200,afade=in:d=0.15,afade=out:st=0.15:d=0.2,volume={v}")
def tap(sec, v=.4): at(sec, f"anoisesrc=c=brown:a=0.6:d=0.07,lowpass=f=900,afade=out:d=0.07,volume={v}")
def steps(a, b, every=.42, v=.18):
    x = a
    while x < b: tap(x, v); x += every
def bed(dur, v=.06): at(0, f"anoisesrc=c=pink:a=0.2:d={dur},highpass=f=200,lowpass=f=2500,volume={v}")
def run(folder, vid="out/video.mp4", outf="out/final.mp4"):
    os.chdir(folder)
    F = "".join(f"{c}[s{i}];" for i, c in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S)))
    F += f"amix=inputs={len(S)}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1.5[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    open("out/afc.txt", "w").write(F)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", "assets/vo-full.mp3", "-filter_complex_script", "out/afc.txt", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", outf], check=True)
    print("mixed", len(S), "sfx ->", outf)
