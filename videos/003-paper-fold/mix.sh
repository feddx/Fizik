#!/bin/bash
# Mix VO + synthesized SFX onto the rendered animation -> out/final.mp4 (free)
set -e
cd "$(dirname "$0")"
sw(){ echo "anoisesrc=c=pink:a=0.5:d=0.3,bandpass=f=3000:w=2500,afade=in:d=0.05,afade=out:st=0.1:d=0.2,adelay=$1|$1,volume=$2"; }
F=""; i=0
for ms in 1000 1900 3100 3550 3900 4200 4500; do F+="$(sw $ms 0.5)[s$i];"; i=$((i+1)); done
F+="sine=f=90:d=0.35,afade=out:d=0.35,adelay=5240|5240,volume=0.9[s$i];"; i=$((i+1))           # stuck thunk
for ms in 7000 7300 7600 7900 8200 8500; do F+="sine=f=880:d=0.06,afade=out:d=0.06,adelay=$ms|$ms,volume=0.25[s$i];"; i=$((i+1)); done  # doubling ticks
for r in "17000 1600" "21000 1800"; do set -- $r; F+="anoisesrc=c=brown:a=0.6:d=$(echo "$2/1000"|bc -l),highpass=f=200,lowpass=f=2500,afade=in:d=0.4,afade=out:st=0.9:d=0.7,adelay=$1|$1,volume=0.5[s$i];"; i=$((i+1)); done  # zoom whoosh
F+="sine=f=1320:d=0.5,afade=out:d=0.5,adelay=22920|22920,volume=0.3[s$i];"; i=$((i+1))          # moon chime
F+="sine=f=1046:d=0.6,afade=out:d=0.6,adelay=36020|36020,volume=0.3[s$i];"; i=$((i+1))          # record ding
L=""; for j in $(seq 0 $((i-1))); do L+="[s$j]"; done
F+="${L}amix=inputs=$i:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]"
ffmpeg -v error -y -i out/video.mp4 -i assets/vo-archie-tight.mp3 -filter_complex "$F" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/final.mp4
echo done
