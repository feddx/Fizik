import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../tools'))
from mixlib import *
# #033 stop pumping your brakes: light pad bed, tick on chips/tags, low taps on the foot, swish on the scene dips, dings on STOMP / STAY / STEER, thud on the stomp.
# Times come from anim.html (pump peaks 0.275/1.325/2.375, X 3.0, dips 9.9/14.0/21.5/26.4/32.4, lock 10.15, ABS 17.3, buzz 26.6, words 33.86/34.32/35.26, stomp 36.14, check 39.3).
END = 43.0
bed(END, 0.04)
# light music bed: a slow A-minor pad with a soft tremolo, fades in and out
for f, v in [(220.0, 0.030), (261.63, 0.022), (329.63, 0.020), (440.0, 0.008)]:
    at(0.0, f"sine=f={f}:d={END},tremolo=f=0.3:d=0.5,afade=in:d=2,afade=out:st={END - 2.5}:d=2.5,volume={v}")
def tick(sec, v=0.09): at(sec, f"sine=f=1500:d=0.05,afade=out:d=0.05,volume={v}")
def lowtap(sec, v=0.5): tap(sec, v); at(sec, f"sine=f=110:d=0.12,afade=out:d=0.12,volume={v * 0.5:.2f}")
def buzz(sec, dur, v=0.05, f=190): at(sec, f"sine=f={f}:d={dur},tremolo=f=7.5:d=1,afade=in:d=0.1,afade=out:st={dur - 0.2:.2f}:d=0.2,volume={v}")
# hook: the lead car's brake lights flash on frame 0; the foot pumps three times, then the red X
tick(0.02, 0.12); beep(0.02, 1800, 0.05, 0.08)
for x in [0.275, 1.325, 2.375]: lowtap(x, 0.42)
beep(3.0, 220, 0.22, 0.10)
# WHY tag, OLD CARS chip
tick(5.3, 0.08); tick(7.7, 0.12)
# dips between scenes
for x in [9.9, 14.0, 21.5, 26.4, 32.4]: swish(x - 0.12, 0.16)
# old car: the slam, wheels lock, skid
lowtap(10.1, 0.45); thud(10.15, 0.45)
at(10.2, "anoisesrc=c=pink:a=0.3:d=2.9,highpass=f=1500,lowpass=f=5000,afade=in:d=0.2,afade=out:st=2.4:d=0.5,volume=0.06")
tick(12.7, 0.1)
# modern car: ABS chip, computer chip, many pulses a second
tick(14.0, 0.12); ding(14.4, 880, 0.12)
tick(17.3, 0.12); buzz(17.3, 3.6, 0.05)
# the clash: pumping foot against ABS pulses, the red bar grows
tick(21.8, 0.1); buzz(22.0, 4.3, 0.04, 170)
for x in [22.0, 22.9, 23.8, 24.7, 25.6]: lowtap(x, 0.22)
beep(25.6, 200, 0.2, 0.09)
# the buzz: normal, with a speaker glyph
buzz(26.6, 5.2, 0.05); tick(28.2, 0.1); tick(31.3, 0.12)
# THE FIX: three dings on the three words
ding(33.86, 1046, 0.22); ding(34.32, 1175, 0.22); ding(35.26, 1318, 0.26)
# replay: the stomp, ABS buzz while holding, steer tick, green check
thud(36.14, 0.5); lowtap(36.14, 0.4)
buzz(36.4, 2.9, 0.035)
tick(37.45, 0.1); tick(38.6, 0.1)
ding(39.3, 1318, 0.22); ding(39.42, 1568, 0.18)
# CTA
tick(40.55, 0.1)
run(os.path.dirname(os.path.abspath(__file__)))
