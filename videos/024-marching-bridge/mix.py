import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
F, F2 = 0.9, 0.8
OFFS = [0, 1.9, 3.7, .8, 2.6, 5.1]
SWPH = .9
bed(57)
def stomp(sec, v=.5):
    tap(sec, v); at(sec, f"sine=f=80:d=0.12,afade=out:d=0.12,volume={v * .6:.2f}")
def ease(p): p = max(0, min(1, p)); return 4*p*p*p if p < .5 else 1 - (-2*p + 2)**3 / 2
def off_frac(t): return ease((t - 36.3) / 1.5)
def phi(i, t): return math.pi * F * t + math.pi / 4 + SWPH / 2 + OFFS[i] * off_frac(t)
def foots(i, a, b):  # per-soldier footfall times (same maths as anim.html)
    out = []; t = a; prev = math.floor((phi(i, a) - math.pi / 2) / math.pi)
    while t <= b:
        k = math.floor((phi(i, t) - math.pi / 2) / math.pi)
        if k > prev: out.append(t)
        prev = k; t += .01
    return out
# in step: all feet land together on each sway peak (one loud stomp per beat)
k = 0
while (k + .25) / F - SWPH / (2 * math.pi * F) < 29.3:
    t = (k + .25) / F - SWPH / (2 * math.pi * F)
    if t > .2: stomp(t, .5)
    k += 1
k = 0
while (k + .25) / F < 36.5:
    t = (k + .25) / F - SWPH / (2 * math.pi * F)
    if t > 36.0: stomp(t, .45)
    k += 1
# break step: footfalls scatter, one light tap per soldier
for i in range(6):
    for ft in foots(i, 36.5, 43.0): tap(ft, .13)
    for ft in foots(i, 53.9, 56.8): tap(ft, .11)
# London: random crowd murmur of steps, then in step on the beat
import random; random.seed(24)
x = 43.3
while x < 48.9: tap(x, .07); x += random.uniform(.12, .28)
x = 49.0
while x < 51.2: tap(x, .07 + (x - 49) * .03); x += random.uniform(.12, .3) * (1 - (x - 49) / 3)
k = 0
while (k + .25) / F2 < 53.4:
    t = (k + .25) / F2
    if t > 51.0: stomp(t, .35)
    k += 1
# creak tone for sway (grows with amplitude), slow tremolo at the sway rate
at(1.0, "sine=f=95:d=28.2,tremolo=f=0.9:d=0.9,afade=in:d=8,afade=out:st=26:d=2.2,volume=0.06")
at(36.1, "sine=f=95:d=3.2,tremolo=f=0.9:d=0.9,afade=out:st=1.5:d=1.7,volume=0.04")
at(44.0, "sine=f=120:d=8.5,tremolo=f=0.8:d=0.9,afade=in:d=3,afade=out:st=7:d=1.5,volume=0.06")
# swing pushes
for x in [15.28, 16.39, 17.5]: beep(x, 520, .06, .12)
swish(11.9); swish(24.7); swish(43.1); swish(36.0, .15)
# the fall
beep(29.3, 2200, .05, .3); thud(29.3, .9); swish(29.4, .3)
ding(31.2, 784, .22)
# dampers + CTA
ding(52.6, 1046, .3); ding(53.9, 1318, .25)
run(os.path.dirname(os.path.abspath(__file__)))
