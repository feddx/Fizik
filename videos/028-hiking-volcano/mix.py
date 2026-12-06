import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #028 hiking volcano: soft nature + wind bed, low rumble from the quake to the blast, swish on cuts, tick on chips, ding on THE TWIST.
# Times come from anim.html (camera keys, cards, chips, quake 24.4, slide 26.6, blast 30.8, twist 35.8).
D = 46.4
bed(D, 0.05)
at(0.0, f"anoisesrc=c=pink:a=0.2:d={D},lowpass=f=700,highpass=f=80,tremolo=f=0.25:d=0.6,afade=in:d=1.5,afade=out:st={D-2}:d=2,volume=0.05")
# birds-ish air: faint high shimmer in the calm opening and the CTA
at(0.0, "anoisesrc=c=white:a=0.1:d=2.2,highpass=f=3500,lowpass=f=6000,tremolo=f=3:d=0.7,afade=out:d=0.6,volume=0.012")
at(43.5, "anoisesrc=c=white:a=0.1:d=2.9,highpass=f=3500,lowpass=f=6000,tremolo=f=3:d=0.7,afade=in:d=0.4,afade=out:st=2.2:d=0.7,volume=0.012")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
def lowtap(sec, v=0.5): tap(sec, v); at(sec, f"sine=f=110:d=0.12,afade=out:d=0.12,volume={v * 0.5:.2f}")
# hook: the summit flash on "explodes"
thud(2.22, 0.7); swish(2.2, 0.1)
# cuts and camera moves
swish(3.3, 0.16); swish(11.2, 0.2); swish(26.0, 0.2); swish(30.5, 0.16); swish(35.9, 0.18); swish(43.4, 0.2)
# chips
tick(3.5, 0.12)
tick(15.3, 0.1)
tick(18.9, 0.12); tick(22.3, 0.12); tick(28.3, 0.12)
tick(33.5, 0.12)
tick(38.3, 0.1); tick(40.4, 0.08); tick(42.15, 0.1)
beep(24.5, 300, 0.12, 0.08)
# rumble: quake -> slide -> blast
at(24.4, "anoisesrc=c=brown:a=0.8:d=7.4,lowpass=f=140,afade=in:d=2.5,afade=out:st=4.4:d=3,tremolo=f=9:d=0.5,volume=0.5")
at(24.4, "sine=f=42:d=7.4,afade=in:d=2.5,afade=out:st=4.4:d=3,tremolo=f=7:d=0.4,volume=0.18")
thud(26.65, 0.5)
at(26.6, "anoisesrc=c=brown:a=0.8:d=1.8,lowpass=f=400,afade=out:st=0.6:d=1.2,volume=0.35")
# the cap pops off the soda
beep(29.15, 1700, 0.04, 0.12); swish(29.2, 0.12)
# the blast
thud(30.85, 0.9); thud(31.4, 0.5)
at(30.8, "anoisesrc=c=brown:a=0.9:d=4.0,lowpass=f=600,afade=in:d=0.2,afade=out:st=1.5:d=2.5,volume=0.55")
# THE TWIST
ding(35.9, 1046, 0.3)
run(os.path.dirname(os.path.abspath(__file__)))
