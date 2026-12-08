import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #030 car theft (arms race): light bed that drops under "one last thing", ding on each defense, thud/swish on every villain move.
at(0.0, "anoisesrc=c=pink:a=0.2:d=48.6,highpass=f=200,lowpass=f=2500,afade=out:st=47.4:d=1.2,volume=0.05")
at(0.0, "sine=f=110:d=48.4,tremolo=f=0.5:d=0.3,afade=in:d=1.5,afade=out:st=47.0:d=1.4,volume=0.012")
at(48.4, "anoisesrc=c=pink:a=0.2:d=10.4,highpass=f=200,lowpass=f=1800,afade=in:d=0.6,afade=out:st=9.4:d=1.0,volume=0.018")
at(48.4, "sine=f=55:d=10.4,tremolo=f=1.2:d=0.5,afade=in:d=0.8,afade=out:st=9.2:d=1.2,volume=0.03")
at(58.8, "anoisesrc=c=pink:a=0.2:d=6.0,highpass=f=200,lowpass=f=2500,afade=in:d=0.8,afade=out:st=4.5:d=1.5,volume=0.05")
# builds: a ding on every defense chip
for x, f in [(5.8, 784), (15.6, 880), (28.8, 988), (31.9, 1046), (44.1, 1175), (46.4, 1318), (56.2, 1568)]: ding(x, f, 0.2)
ding(8.0, 1046, 0.16); ding(58.4, 784, 0.3); ding(59.2, 1046, 0.2)
# villain moves: thud / swish
for x, v in [(2.3, 0.6), (3.45, 0.6), (14.0, 0.5), (26.35, 0.5), (41.9, 0.7), (51.5, 0.5)]: thud(x, v)
for x in [0.3, 2.9, 12.2, 13.45, 24.3, 24.9, 25.5, 34.5, 35.2, 35.95, 42.6, 52.2, 53.3, 57.0]: swish(x, 0.16)
# failures: low buzz
for x in [9.35, 19.0, 30.3, 37.0, 57.8]: beep(x, 150, 0.35, 0.12)
# alarm beeps when the car tilts
for k in range(8): beep(44.7 + k * 0.3, 1400 if k % 2 else 1000, 0.12, 0.08)
# scene cuts
for x in [4.45, 14.75, 20.15, 48.3, 59.05, 62.1]: swish(x, 0.18)
tap(0.35, 0.3); tap(0.65, 0.3); tap(1.45, 0.3); tap(1.7, 0.3)
run(os.path.dirname(os.path.abspath(__file__)))
