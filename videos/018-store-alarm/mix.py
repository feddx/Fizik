import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
bed(44)
steps(0, 1.95)
def alarm(a, b):
    x = a
    while x < b: beep(x, 2600, .18, .16); beep(x + .22, 2100, .18, .16); x += .5
alarm(1.98, 3.6); thud(1.98, .6); alarm(35.35, 37.2); thud(35.35, .5)
at(7.7, "sine=f=180:d=4.4,afade=in:d=0.6,afade=out:st=3.6:d=0.8,volume=0.10")  # pillar hum (audible stand-in)
swish(12.3); beep(13.0, 1320, .3, .12)
steps(20.7, 22.4); ding(23.0, 784, .25); tap(24.0, .7)
for x in [29.9, 30.9, 31.7]: beep(x, 1200, .06, .2)
steps(33.1, 35.3); steps(37.4, 38.9); ding(39.4, 1046, .3)
steps(40.1, 41.7); ding(41.0, 1318, .25)
run(os.path.dirname(os.path.abspath(__file__)))
