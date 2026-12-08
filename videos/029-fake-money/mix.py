import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #029 fake money (arms race): light bed, ding for every defense, low thud/swish for every villain move, quiet bed under "one last thing".
END = 67.4
at(0, "anoisesrc=c=pink:a=0.2:d=48.5,highpass=f=200,lowpass=f=2500,afade=out:st=47.5:d=1,volume=0.05")
at(0, "sine=f=130:d=48.5,tremolo=f=0.5:d=0.3,afade=in:d=1.5,afade=out:st=47.5:d=1,volume=0.012")
at(48.5, "sine=f=90:d=18.9,afade=in:d=1.5,afade=out:st=16.5:d=2.4,volume=0.01")  # quiet bed under the final
for x in [3.75, 10.3, 19.5, 28.5, 33.5, 39.85]: ding(x, 784, 0.18); beep(x + .12, 1175, .08, .08)   # defense built
for x in [8.95, 17.95, 27.4, 55.45]: thud(x, 0.7); swish(x - .25, 0.16)                             # villain beats it
for x in [7.3, 10.0, 16.0, 18.85, 25.2, 27.6, 33.0, 37.1, 48.5, 54.7, 56.5, 62.2, 65.1]: swish(x - .15, 0.12)  # scene cuts
for x in [0.9, 1.5, 2.1, 2.7]: tap(x, 0.2)                                                           # copier spit
steps(7.5, 8.7, .3, .12); steps(14.6, 15.9, .35, .12); steps(48.6, 50.2, .35, .1)
ding(37.2, 523, .12); ding(42.9, 220, .15); ding(47.1, 880, .18)                                    # pen: dark / pale
ding(58.7, 1046, .22); ding(60.3, 1318, .22); ding(61.0, 784, .3); thud(61.1, .6)                    # final catch
ding(62.4, 1046, .2); ding(62.6, 1568, .14)
run(os.path.dirname(os.path.abspath(__file__)))
