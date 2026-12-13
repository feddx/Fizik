import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #032 ten and two: light road + engine bed, a tick on chips, swish on cuts, thud when the airbag bursts, ding on each green check / the rule card.
# Times come from anim.html (burst 14.22 / 21.3 / 29.64, checks 25.9 / 40.0, x 36.9, rule card 41.82) and words-full.json.
END = 47.9
bed(END, 0.05)
at(0.0, f"anoisesrc=c=pink:a=0.2:d={END},lowpass=f=700,highpass=f=80,tremolo=f=0.25:d=0.6,afade=in:d=1.5,afade=out:st={END-2}:d=2,volume=0.04")
at(0.0, f"sine=f=62:d={END},tremolo=f=5:d=0.5,afade=in:d=1.5,afade=out:st={END-2}:d=2,volume=0.04")
at(0.0, f"sine=f=124:d={END},tremolo=f=7:d=0.3,afade=in:d=1.5,afade=out:st={END-2}:d=2,volume=0.012")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
def lowtap(sec, v=0.5): tap(sec, v); at(sec, f"sine=f=110:d=0.12,afade=out:d=0.12,volume={v * 0.5:.2f}")
# hook: clipboard on frame 0, airbag icon pulses in the hub
tick(0.1, 0.1); tick(2.6, 0.1); tick(3.15, 0.1); tick(3.85, 0.14); beep(3.85, 2200, 0.05, 0.07)
# cuts / tag changes
for s, v in [(5.4, .16), (10.85, .16), (16.5, .16), (23.8, .18), (31.6, .16), (37.8, .16), (41.7, .16), (45.15, .18)]: swish(s, v)
# NEW RULE: AAA chip, 9 & 3 chip
tick(7.6, 0.1); tick(9.4, 0.12)
# hub highlight
tick(11.08, 0.1); tick(12.5, 0.08)
# burst 1: crash flash, then the bag
lowtap(13.2, 0.3); thud(14.22, 0.8); swish(14.25, 0.2); tick(14.3, 0.08)
# risk: arms in the bag's path, then the bag throws them up (impact)
tick(16.9, 0.1); tick(18.75, 0.1); lowtap(18.95, 0.25)
thud(21.3, 0.8); swish(21.35, 0.18); lowtap(21.7, 0.4)
# FIX: hands drop to 9 and 3 -> ding, bag opens between the arms (soft thud), ding
tick(24.2, 0.1); ding(25.95, 1046, 0.3)
thud(29.64, 0.45); swish(29.66, 0.12); ding(30.2, 1318, 0.18)
# hand over hand: arm crosses, hub flashes red, x
swish(33.5, 0.14); lowtap(35.7, 0.3); beep(36.0, 330, 0.12, 0.1); beep(36.4, 330, 0.12, 0.1)
beep(36.95, 196, 0.35, 0.22)
# push-pull, check
tick(38.2, 0.1); tick(39.2, 0.1); ding(40.05, 1175, 0.28)
# rule card
ding(41.9, 1318, 0.3)
# CTA
tick(45.3, 0.1); tick(45.75, 0.08)
run(os.path.dirname(os.path.abspath(__file__)))
