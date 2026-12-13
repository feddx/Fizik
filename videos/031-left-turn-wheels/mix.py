import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #031 left-turn wheels: light music bed (soft pad + slow arpeggio), thud on each hit, low alarm beeps on the danger beat, ding on each fix beat.
# Times come from words-full.json (hits 14.0, hit 20.8, hit 24.4, keep 34.8, open 38.8, Straight 40.9, turn 42.2) and anim.html (cards, resets).
D = 46.5
bed(D, 0.03)
# music bed: Am pad with slow tremolo, plus a gentle pluck arpeggio (Am - F - C - G, 2.4 s each)
for f, v in [(110, 0.035), (220, 0.022), (261.6, 0.016), (329.6, 0.014)]:
    at(0.0, f"sine=f={f}:d={D},tremolo=f=0.3:d=0.4,afade=in:d=2,afade=out:st={D-2.5}:d=2.5,volume={v}")
CH = [[220, 261.6, 329.6, 261.6], [174.6, 220, 261.6, 220], [261.6, 329.6, 392, 329.6], [196, 246.9, 293.7, 246.9]]
x, i = 0.6, 0
while x < D - 2:
    f = CH[(i // 4) % 4][i % 4]; at(x, f"sine=f={f*2:.1f}:d=0.5,afade=out:d=0.5,volume=0.03"); x += 0.6; i += 1
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
# hook: first motion
tick(0.2, 0.1)
# tags / cards
swish(5.9, 0.14); swish(8.3, 0.16); swish(15.4, 0.14); swish(18.5, 0.16); swish(22.1, 0.16); swish(32.4, 0.16); swish(41.0, 0.14); swish(43.5, 0.12)
tick(10.4, 0.1)           # wheel starts to turn
# impacts: thud
thud(14.0, 0.8); thud(20.8, 0.6); thud(24.3, 0.85)
tap(14.0, 0.4); tap(20.8, 0.3); tap(24.3, 0.45)
# danger: low alarm beeps while the oncoming car is close
for x in [26.4, 26.9, 27.4, 27.9, 28.4]: beep(x, 440, 0.12, 0.08)
tick(29.4, 0.1); tick(31.0, 0.1)
# THE FIX: ding on every fix beat
ding(33.4, 1046, 0.28)    # handbook card
ding(34.8, 1318, 0.2)     # "keep"
ding(38.6, 1175, 0.22)    # gap opens
ding(40.9, 1046, 0.28)    # STRAIGHT while waiting
ding(42.2, 1318, 0.28)    # TURN when going
tick(43.6, 0.1)
run(os.path.dirname(os.path.abspath(__file__)))
