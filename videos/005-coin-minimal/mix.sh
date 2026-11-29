#!/bin/bash
# VO + synthesized SFX -> out/final.mp4 (free)
set -e; cd "$(dirname "$0")"
S=(
 "anoisesrc=c=white:a=0.3:d=7.5,bandpass=f=2600:w=800,afade=in:d=0.5,afade=out:st=6.8:d=0.7,adelay=300|300,volume=0.25"
 "sine=f=660:d=0.08,afade=out:d=0.08,adelay=4700|4700,volume=0.3"
 "sine=f=880:d=0.08,afade=out:d=0.08,adelay=6100|6100,volume=0.3"
 "anoisesrc=c=pink:a=0.5:d=2.8,bandpass=f=1500:w=1200,afade=in:d=1.8,afade=out:st=2.5:d=0.3,adelay=8600|8600,volume=0.45"
 "sine=f=3200:d=0.3,afade=out:d=0.3,adelay=11400|11400,volume=0.4"
 "anoisesrc=c=brown:a=0.7:d=1.2,bandpass=f=220:w=150,afade=in:d=0.3,afade=out:st=0.6:d=0.6,adelay=12000|12000,volume=0.9"
 "anoisesrc=c=pink:a=0.4:d=1.0,bandpass=f=900:w=600,afade=in:d=0.3,afade=out:st=0.5:d=0.5,adelay=13200|13200,volume=0.4"
 "sine=f=1046:d=0.5,afade=out:d=0.5,adelay=20600|20600,volume=0.3"
 "sine=f=880:d=0.08,afade=out:d=0.08,adelay=24800|24800,volume=0.3"
 "sine=f=420:d=0.18,afade=out:d=0.18,adelay=26450|26450,volume=0.7"
 "sine=f=3000:d=0.25,afade=out:d=0.25,adelay=26800|26800,volume=0.35"
 "sine=f=330:d=0.25,afade=out:d=0.25,adelay=28000|28000,volume=0.35"
 "sine=f=330:d=0.25,afade=out:d=0.25,adelay=32300|32300,volume=0.35"
)
F=""; L=""; for i in "${!S[@]}"; do F+="${S[$i]}[s$i];"; L+="[s$i]"; done
F+="${L}amix=inputs=${#S[@]}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]"
ffmpeg -v error -y -i out/video.mp4 -i assets/vo-full.mp3 -filter_complex "$F" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/final.mp4
echo done
