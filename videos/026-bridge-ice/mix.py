import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #026 bridges freeze: soft wind + engine bed, a tick when chips appear, swish on cuts, low tap on the cold arrows, ding on the sign.
# Times come from anim.html (camera keys, x-ray cut 8.3-19.9, chips, cards, sign pop 28.6, speed chip 32.4).
bed(42.3, 0.05)
# wind: slow swell under the whole video
at(0.0, "anoisesrc=c=pink:a=0.2:d=42.3,lowpass=f=700,highpass=f=80,tremolo=f=0.25:d=0.6,afade=in:d=1.5,afade=out:st=40.3:d=2,volume=0.05")
# engine hum, a touch of tremolo
at(0.0, "sine=f=62:d=42.3,tremolo=f=5:d=0.5,afade=in:d=1.5,afade=out:st=40.3:d=2,volume=0.04")
at(0.0, "sine=f=124:d=42.3,tremolo=f=7:d=0.3,afade=in:d=1.5,afade=out:st=40.3:d=2,volume=0.012")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
def lowtap(sec, v=0.5): tap(sec, v); at(sec, f"sine=f=110:d=0.12,afade=out:d=0.12,volume={v * 0.5:.2f}")
# hook: the deck glints white on "bridge"
tick(0.8, 0.12); beep(0.8, 2400, 0.05, 0.08)
# cuts
swish(3.2, 0.14); swish(8.4, 0.2); swish(19.4, 0.2); swish(23.3, 0.2); swish(28.4, 0.18); swish(32.4, 0.16); swish(39.5, 0.18)
# cross-section: heat rises, thermometer chips, cold arrows (low tap), heat leaks
tick(9.4, 0.08); tick(10.7, 0.1)
tick(14.4, 0.1); lowtap(14.7); lowtap(16.0)
tick(17.75, 0.08)
beep(19.2, 700, 0.08, 0.08)
# wet vs ice chips
tick(20.0, 0.12); tick(21.5, 0.12)
# zoom: magnifier card, ice glints
tick(25.15, 0.12); beep(26.2, 2600, 0.04, 0.06); beep(26.9, 3000, 0.04, 0.05)
# the sign
ding(28.7, 1046, 0.3)
# THE FIX: speed chip, brake, ghost slide
tick(32.5, 0.12); lowtap(32.8, 0.35)
for x in [33.5, 34.2, 34.9]: tick(x, 0.05)
tick(35.8, 0.12)
swish(36.5, 0.12); beep(37.45, 220, 0.12, 0.1)
ding(38.6, 1318, 0.18)
# CTA
tick(39.7, 0.1)
run(os.path.dirname(os.path.abspath(__file__)))
