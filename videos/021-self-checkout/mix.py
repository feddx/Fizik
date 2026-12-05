import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
bed(46)
at(0, "anoisesrc=c=pink:a=0.2:d=46,lowpass=f=600,volume=0.05")   # store room tone
swish(0.1, .15); tap(1.2, .4)
beep(9.6, 1760, .12, .25)                                       # scanner
swish(14.0); tap(14.5, .5); ding(16.8, 1046, .2)
def alert(a): beep(a, 440, .25, .2); beep(a + .3, 349, .35, .2)
for a in [17.7, 24.6, 27.0, 28.0, 29.2]: alert(a)
tap(24.55, .7); tap(26.95, .4); tap(27.95, .4)
swish(30.4, .2); tap(33.0, .5); ding(33.1, 1318, .22)
for x in [39.5, 39.9, 40.3]: beep(x, 988, .08, .15)
ding(41.0, 1046, .2)
run(os.path.dirname(os.path.abspath(__file__)))
