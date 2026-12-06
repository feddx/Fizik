import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #027 checkout line: soft store bed + hum, register beep for every served shopper, swish on cuts, ding on THE FIX and "shorter".
# Serve-end times come from the queue sim in anim.html (window.EV).
bed(36.3, 0.05)
at(0.0, "sine=f=120:d=36.3,tremolo=f=0.5:d=0.3,afade=in:d=1.5,afade=out:st=34.3:d=2,volume=0.012")
def tick(sec, v=0.08): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
# separate lines: lines 1 and 3 flow fast, line 2 (the slow cart) is slow
for x in [0.90, 4.25, 7.70, 10.95, 13.80]: tick(x, 0.09)
for x in [1.60, 5.25, 8.47, 12.32, 15.60]: tick(x, 0.07)
# snake line: next shopper to next open register
for x in [22.90, 26.88, 30.35, 33.82]: tick(x, 0.09)
for x in [24.30, 28.07, 31.52, 35.58]: tick(x, 0.07)
# slow cart price check: low pulses
for x in [1.0, 1.6, 2.2]: beep(x, 300, 0.08, 0.08)
# cuts
swish(2.7, 0.14); swish(10.2); swish(14.2, 0.15); swish(18.0, 0.2); swish(28.0); swish(30.6); swish(33.1, 0.2)
# THE FIX and "shorter"
ding(18.15, 784, 0.18); ding(29.45, 1046, 0.22)
run(os.path.dirname(os.path.abspath(__file__)))
