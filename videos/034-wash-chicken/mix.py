import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #034 don't rinse raw chicken: light kitchen bed, tap water hiss while the tap runs, ticks on chips, thuds on the splash bursts, dings on the fix beats.
# Times come from anim.html (spread burst 3.8, splash 15.4, 60% card 20.5, wipe 26.9-29, probe 32.3, 165 at 34.05, safe 36.6, no rinse 38.2, timer 41.3-43.6).
END = 46.44
bed(END, 0.05)
# water hiss while the tap runs: 0-18.9, 39.6-44.0, 44.3-end
def hiss(a, b, v=0.05): at(a, f"anoisesrc=c=white:a=0.2:d={b - a:.2f},highpass=f=1500,lowpass=f=6000,afade=in:d=0.3,afade=out:st={b - a - 0.4:.2f}:d=0.4,volume={v}")
hiss(0.0, 18.9); hiss(39.6, 44.0); hiss(44.3, END)
# soft low hum under the whole video
at(0.0, f"sine=f=110:d={END},tremolo=f=0.3:d=0.5,afade=in:d=1.5,afade=out:st={END - 2:.2f}:d=2,volume=0.012")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
def lowtap(sec, v=0.5): tap(sec, v); at(sec, f"sine=f=110:d=0.12,afade=out:d=0.12,volume={v * 0.5:.2f}")
# hook: germs glow on "germs", spread burst on "spreading"
tick(3.15, 0.12); thud(3.85, 0.45)
# cuts / beat changes
swish(5.0, 0.14); swish(14.75, 0.18); swish(18.75, 0.16); swish(29.7, 0.16); swish(39.6, 0.16); swish(44.0, 0.14)
# bacteria card: names pop
tick(7.1, 0.12); tick(8.0, 0.12)
# no-rinse sign on "kill"
lowtap(9.9, 0.4)
# crossed-out icons: salt, vinegar, lemon
for x in [11.8, 12.9, 13.8]: tick(x, 0.12); lowtap(x + 0.32, 0.35)
# the splash: thud + pills
thud(15.45, 0.6); tick(16.5, 0.1); tick(17.45, 0.1); tick(17.7, 0.1); tick(17.95, 0.1)
# study card: 60% counts up, then the sponge wipe
tick(18.95, 0.1)
for x in [20.55, 20.7, 20.85, 21.0, 21.15, 21.3]: tick(x, 0.06)
thud(20.6, 0.4)
tick(26.05, 0.1); swish(26.9, 0.1); swish(27.7, 0.1); swish(28.5, 0.1)
tick(29.05, 0.12)
# THE FIX: heat, probe, 165, safe, no rinse
at(31.7, "sine=f=180:d=0.5,afade=out:d=0.5,volume=0.08")
tick(32.4, 0.12); tick(32.45, 0.1)
for x in [32.9, 33.2, 33.5, 33.8]: tick(x, 0.05)
ding(34.1, 1046, 0.3); ding(34.35, 1318, 0.22)
ding(36.65, 1318, 0.25)
lowtap(38.2, 0.4); ding(38.3, 1046, 0.2)
# hands: timer ticks, done ding
for x in [41.3 + k * 0.23 for k in range(10)]: tick(x, 0.05)
ding(43.7, 1318, 0.28)
# CTA: red sign
lowtap(45.0, 0.45); tick(44.1, 0.1)
run(os.path.dirname(os.path.abspath(__file__)))
