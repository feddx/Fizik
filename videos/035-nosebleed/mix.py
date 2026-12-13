import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #035 nosebleed: light bed, thud on impacts (X stamp, swallow, emergency), ding on each fix beat. Times from anim.html and words-full.json.
D = 47.8
bed(D, 0.04)
at(0.0, f"sine=f=220:d={D},tremolo=f=0.3:d=0.5,afade=in:d=1.5,afade=out:st={D-2}:d=2,volume=0.012")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
# hook: red X lands on frame 0
thud(0.05, 0.6); tick(0.9, 0.08)
# why it fails: blood reaches the throat, swallow, cough / choke / throw up
swish(6.9, 0.14); tap(9.7, 0.5); thud(9.85, 0.45)
tick(11.2, 0.1); tick(12.0, 0.1); tick(12.7, 0.1)
# fix
swish(14.2, 0.18); ding(15.2, 1046, 0.28); ding(17.95, 1318, 0.22)
# pinch
swish(19.4, 0.16); tap(20.0, 0.45); ding(20.1, 880, 0.2)
tick(21.9, 0.1); tick(24.1, 0.1); tick(26.5, 0.1)
# both sides, mouth, timer
swish(28.4, 0.14); ding(28.6, 1046, 0.22); tick(32.2, 0.08)
tick(34.0, 0.08)
for x in [34.8, 35.3, 35.8, 36.3]: tick(x, 0.05)
# help
swish(36.5, 0.14); thud(40.4, 0.5)
# recap
ding(42.2, 988, 0.18); ding(43.1, 1174, 0.18); ding(44.4, 1318, 0.2)
# CTA + head tips back again
tick(45.4, 0.1); swish(46.4, 0.14); thud(46.8, 0.4)
run(os.path.dirname(os.path.abspath(__file__)))
