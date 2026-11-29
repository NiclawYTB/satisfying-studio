"""Calm soundtrack: a kalimba note on every bounce, climbing gently as the ball grows,
a soft glass chord when the circle is full. Mid register only, low-passed."""
import pickle
import numpy as np
from common5 import *
from calm import Mixer, kalimba, glass, swell, pad, scale_note, write_wav
from timewarp import Warp

SIM = pickle.load(open("sim5.pkl", "rb"))
T_FILL, T_END = SIM["t_fill"], SIM["t_end"]
WARP = Warp([(T_FILL - 0.35, T_FILL + 0.3, 0.3)], T_END)
V = lambda t: float(WARP.v_of_t(t))
V_END = V(T_END)
BASE = 57 + KEY
mx = Mixer(V_END, SEED)
mx.put(pad([BASE - 12, BASE - 5, BASE, BASE + 4], V_END + 1), 0.0, 1.0, 0, send=0.4)
last = -1.0
B = SIM["bounces"]
for i, (t, ang, r, sp) in enumerate(B[:-1]):
    frac = (r - R0) / (R * FILL_FRAC - R0)
    v = V(t)
    if v - last < 0.065:                       # very dense end: skip some notes, never a buzz
        continue
    last = v
    idx = min(9, int(frac * 6) + (i % 4))      # little rising arpeggio, top note A5 at most
    pan = float(np.cos(ang)) * 0.5
    mx.put(kalimba(scale_note(idx, BASE), 0.4), v, 0.28 + 0.1 * frac, pan, send=0.45)
    if i % 6 == 5:
        mx.put(glass(scale_note(idx % 5, BASE - 12), 1.6), v, 0.06, -pan, send=0.6)
tf = V(T_FILL)
for i, s in enumerate((0, 2, 4, 5, 7)):
    mx.put(glass(scale_note(s, BASE - 12), 4.0), tf + 0.06 * i, 0.12, (i - 2) * 0.2, send=0.7)
mx.put(swell(1.0), tf - 0.45, 0.5)
mx.put(pad([BASE - 12, BASE - 8, BASE - 5, BASE], 3.0, 1.6), tf, 1.0, 0, send=0.6)
write_wav("out/audio.wav", mx.render(peak=0.45, lowpass=3800))
print("audio", round(V_END, 2), "s calm")
