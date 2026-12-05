import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
bed(35)
beep(1.2, 1500, .07, .2); beep(1.32, 1500, .07, .2); beep(1.44, 1500, .25, .2)
at(1.5, "sine=f=120:d=32,volume=0.05")        # microwave hum
thud(2.7, .5); beep(2.75, 330, .3, .1)
swish(6.7); swish(11.6, .15)
at(14.9, "anoisesrc=c=white:a=0.2:d=4.4,bandpass=f=2400:w=900,afade=in:d=0.5,afade=out:st=3.8:d=0.6,volume=0.12")
tap(24.5, .5); ding(24.7, 1046, .25)
swish(28.6, .25); ding(30.1, 1318, .22)
run(os.path.dirname(os.path.abspath(__file__)))
