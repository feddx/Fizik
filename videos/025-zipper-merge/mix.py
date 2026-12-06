import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #025 zipper merge: engine bed + hum, a soft tick for every merge, swish on cuts, ding on 40%.
# Merge times come from the queue sim in anim.html (E1 cutter, E2 early merges, E3 zipper releases, E4 light-traffic merges).
bed(60.6)
# engine hum under the whole video, a touch of tremolo; slightly louder while cars move off in the zipper
at(0.0, "sine=f=62:d=60.6,tremolo=f=5:d=0.5,afade=in:d=1.5,afade=out:st=58.5:d=2,volume=0.05")
at(0.0, "sine=f=124:d=60.6,tremolo=f=7:d=0.3,afade=in:d=1.5,afade=out:st=58.5:d=2,volume=0.015")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
# hook: the line-cutter zooms up the empty lane, merges at the last cone
swish(0.15, 0.2); swish(3.0, 0.12); tick(3.45, 0.14)
# early merge (E2)
for x in [13.45, 14.35, 15.25]: tick(x)
# zipper (E3): one tick per car taking its turn, left/right/left/right
rel = [32.22, 33.83, 35.43, 37.03, 38.63, 40.23, 41.85, 43.45, 45.07, 46.67, 48.27, 49.88]
for x in rel: tick(x + 0.35, 0.1)
# CTA shot: smooth zipper again (E3 state shifted by 16.9 s)
for x in rel:
    y = x + 0.35 + 16.9
    if 57.4 < y < 60.4: tick(y, 0.08)
# light traffic (E4): fast cars, early merges
for x in [52.82, 54.32]: tick(x, 0.07)
steps(51.2, 56.8, 0.35, 0.05)
# cuts between the scenes
swish(11.0); swish(25.4); swish(51.1); swish(57.45, 0.2)
# stuck exit car: slow low pulses
for x in [23.0, 23.6, 24.2]: beep(x, 300, 0.08, 0.1)
# THE FIX / numbers
ding(25.4, 784, 0.18); ding(43.22, 1046, 0.3); ding(57.5, 1318, 0.2)
run(os.path.dirname(os.path.abspath(__file__)))
