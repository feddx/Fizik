#!/bin/bash
# VO + synthesized SFX -> out/final.mp4 (free). SFX timed to the camera/action beats in anim.html
set -e; cd "$(dirname "$0")"
S=(
 "anoisesrc=c=pink:a=0.5:d=0.55,bandpass=f=2200:w=1800,afade=in:d=0.05,afade=out:st=0.35:d=0.2,volume=0.55"                  # f0: toast scrapes off the edge
 "anoisesrc=c=brown:a=0.5:d=1.4,bandpass=f=500:w=400,afade=in:d=0.3,afade=out:st=1.0:d=0.4,adelay=1100|1100,volume=0.45"      # slow-mo whoosh
 "sine=f=1800:d=0.18,afade=out:d=0.18,adelay=2520|2520,volume=0.35"                                                          # freeze ping on "rigged"
 "sine=f=660:d=0.08,afade=out:d=0.08,adelay=4400|4400,volume=0.3"                                                            # Murphy pill
 "anoisesrc=c=white:a=0.3:d=1.0,bandpass=f=3000:w=2500,afade=in:d=0.2,afade=out:st=0.6:d=0.4,adelay=7400|7400,volume=0.4"     # rewind
 "sine=f=1200:d=0.06,afade=out:d=0.06,adelay=11880|11880,volume=0.35"                                                        # hinge click
 "anoisesrc=c=brown:a=0.5:d=6.3,bandpass=f=400:w=300,afade=in:d=1.5,afade=out:st=5.5:d=0.8,adelay=18300|18300,volume=0.4"     # slow-mo fall
 "anoisesrc=c=brown:a=0.9:d=0.35,lowpass=f=600,afade=out:d=0.35,adelay=24700|24700,volume=1.0"                               # splat
 "sine=f=90:d=0.3,afade=out:d=0.3,adelay=24700|24700,volume=0.8"                                                             # thud
 "anoisesrc=c=pink:a=0.3:d=1.5,bandpass=f=250:w=200,afade=in:d=0.3,afade=out:st=1.1:d=0.4,adelay=29500|29500,volume=0.5"      # table grows
 "anoisesrc=c=brown:a=0.5:d=1.4,bandpass=f=500:w=400,afade=in:d=0.4,afade=out:st=1.0:d=0.4,adelay=31000|31000,volume=0.45"    # long fall
 "sine=f=1046:d=0.5,afade=out:d=0.5,adelay=32400|32400,volume=0.3"                                                           # butter up ding
 "anoisesrc=c=white:a=0.4:d=0.25,bandpass=f=2500:w=2000,afade=out:d=0.25,adelay=38900|38900,volume=0.5"                      # swipe
 "sine=f=1046:d=0.5,afade=out:d=0.5,adelay=40300|40300,volume=0.3"                                                           # butter up ding
)
F=""; L=""; for i in "${!S[@]}"; do c="${S[$i]%%#*}"; F+="$(echo "$c" | sed 's/ *$//')[s$i];"; L+="[s$i]"; done
F+="${L}amix=inputs=${#S[@]}:normalize=0,aformat=channel_layouts=stereo[sf];[1:a]aformat=channel_layouts=stereo,apad=pad_dur=1[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
ffmpeg -v error -y -i out/video.mp4 -i assets/vo-full.mp3 -filter_complex "$F" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/final.mp4
echo done
