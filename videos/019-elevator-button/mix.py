import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
at(0, "sine=f=90:d=40,volume=0.05"); bed(40, .04)                 # cab hum
x = 0.02
while x < 1.9: tap(x, .55); beep(x, 1100, .04, .12); x += 0.35   # jabs
swish(2.0); at(2.3, "sine=f=220:d=0.4,afade=out:d=0.4,volume=0.2")
swish(8.8)
for x in [13.6, 14.4, 15.2]: tap(x, .2)
x = 16.2
while x < 17.5: tap(x, .55); x += 0.35
swish(16.1); beep(21.9, 700, .1, .25); tap(22.5, .7)
at(22.85, "anoisesrc=c=brown:a=0.7:d=0.3,lowpass=f=700,afade=out:d=0.3,volume=0.9"); thud(22.9, .8)
at(24.4, "anoisesrc=c=pink:a=0.3:d=0.8,lowpass=f=900,afade=in:d=0.2,afade=out:st=0.5:d=0.3,volume=0.25")
tap(25.0, .5); at(28.6, "sine=f=440:d=1.4,afade=in:d=0.4,afade=out:st=0.9:d=0.5,volume=0.12")
at(30.9, "anoisesrc=c=pink:a=0.3:d=1.6,lowpass=f=900,volume=0.2"); tap(32.45, .6); ding(32.6, 1046, .3)
at(32.6, "anoisesrc=c=pink:a=0.3:d=0.8,lowpass=f=900,afade=out:st=0.4:d=0.4,volume=0.2")
x = 36.4
while x < 38.4: tap(x, .5); x += 0.25
ding(38.5, 1318, .2)
run(os.path.dirname(os.path.abspath(__file__)))
