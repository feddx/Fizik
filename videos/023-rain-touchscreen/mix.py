import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
bed(33, .05)
at(0, "anoisesrc=c=white:a=0.25:d=33,highpass=f=2500,lowpass=f=9000,volume=0.05")   # rain
for x in [0.9, 1.2, 1.5, 1.8, 2.1, 2.4, 2.7, 3.0, 3.3]: tap(x, .35)
thud(1.7, .4)
swish(6.6); tap(9.4, .5); beep(9.5, 660, .25, .12)
swish(13.7, .15); tap(14.15, .5)
at(16.4, "sine=f=220:d=4,afade=in:d=0.5,afade=out:st=3.4:d=0.6,volume=0.06")
beep(21.4, 520, .2, .2); tap(21.4, .4)
swish(25.2, .3); ding(25.6, 1046, .2)
tap(27.85, .4); tap(28.3, .4); ding(28.6, 1318, .25)
run(os.path.dirname(os.path.abspath(__file__)))
