#!/bin/bash
# VO + synthesized SFX -> out/final.mp4 (free)
set -e; cd "$(dirname "$0")"
S=(
 "anoisesrc=c=brown:a=0.6:d=5.4,highpass=f=60,lowpass=f=700,afade=in:d=0.2,afade=out:st=4.8:d=0.6,volume=0.5"          # falling rumble (hook)
 "sine=f=1400:d=0.12,afade=out:d=0.12,aloop=loop=7:size=13230,adelay=2600|2600,volume=0.18"                          # alarm beeps during countdown
 "sine=f=660:d=0.08,afade=out:d=0.08,adelay=4250|4250,volume=0.3"                                                     # buttons pop
 "anoisesrc=c=pink:a=0.5:d=3.2,bandpass=f=900:w=700,afade=in:d=1.5,afade=out:st=2.9:d=0.3,adelay=14600|14600,volume=0.45" # fall whoosh
 "sine=f=70:d=0.4,afade=out:d=0.4,adelay=17800|17800,volume=1.0"                                                       # impact thud
 "sine=f=880:d=0.08,afade=out:d=0.08,adelay=23100|23100,volume=0.3"                                                    # 76 pop
 "anoisesrc=c=pink:a=0.25:d=7,bandpass=f=1800:w=1200,afade=in:d=1,afade=out:st=6:d=1,adelay=29800|29800,volume=0.35"  # weightless air
 "sine=f=330:d=0.25,afade=out:d=0.25,adelay=35500|35500,volume=0.4"                                                    # no jump buzz
 "anoisesrc=c=white:a=0.4:d=0.6,bandpass=f=4200:w=1500,afade=out:st=0.3:d=0.3,adelay=41700|41700,volume=0.35"         # brake screech
 "sine=f=1046:d=0.5,afade=out:d=0.5,adelay=42300|42300,volume=0.3"                                                     # check chime
)
F=""; L=""; for i in "${!S[@]}"; do F+="${S[$i]%%#*}[s$i];"; L+="[s$i]"; done
F+="${L}amix=inputs=${#S[@]}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]"
F=$(echo "$F" | sed 's/  *\[/[/g; s/ *$//')
ffmpeg -v error -y -i out/video.mp4 -i assets/vo-full.mp3 -filter_complex "$F" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/final.mp4
echo done
