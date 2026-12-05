import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
bed(40, .05)
for x in [0.05, 0.6, 1.2, 1.8]: beep(x, 1500, .05, .15)          # fob presses, nothing
beep(2.65, 1500, .05, .18); ding(3.1, 988, .25); beep(3.35, 660, .12, .3); beep(3.6, 660, .12, .3)   # car chirps
swish(8.2); at(10.5, "sine=f=120:d=1.5,afade=in:d=0.3,afade=out:st=1:d=0.5,volume=0.2")
for x in [12.9, 15.3]: swish(x, .15)
swish(17.9); beep(20.5, 880, .08, .2); at(22.8, "sine=f=330:d=1.4,afade=in:d=0.6,afade=out:st=0.9:d=0.5,volume=0.18"); tap(25.4, .6)
swish(28.0); tap(28.6, .7); beep(29.9, 1320, .1, .2)
beep(32.3, 1500, .05, .15); beep(34.5, 1500, .05, .18); beep(35.05, 660, .12, .3); beep(35.3, 660, .12, .3); ding(35.4, 1318, .2)
run(os.path.dirname(os.path.abspath(__file__)))
