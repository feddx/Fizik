#!/usr/bin/env python3
"""Video #002 — falling coin. Run: python3 edit.py -> out/final.mp4"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from shortmaker import render, frame, BRAND, TOP, W, CYAN, YELLOW, RED, WHITE

A = os.path.join(HERE, "assets")
TMP = os.path.join(HERE, "out", "tmp")
os.makedirs(TMP, exist_ok=True)
clip1, clip5 = f"{A}/clip1-hook.mp4", f"{A}/clip5-bonk.mp4"
last = frame(clip1, "last", f"{TMP}/c1_last.png")
model = frame(clip1, 2.4, f"{TMP}/c1_model.png")

T_B, T_C, T_D, T_E, T_F = 7.04, 11.0, 15.9, 25.25, 31.5
M = W // 2

render({
    "dir": HERE,
    "vo": f"{A}/vo-archie-tight.mp3",
    "segments": [
        {"video": clip1, "end": T_B},
        {"still": last, "end": T_C, "z0": 1.0, "z1": 1.18, "yfrac": 0.35},
        {"still": model, "end": T_D, "z0": 1.0, "z1": 1.12},
        {"still": f"{A}/still-coin.png", "end": T_E, "z0": 1.0, "z1": 1.1},
        {"video": clip5, "end": T_F, "speed": "fit"},
        {"still": BRAND, "end": None, "z0": 1.25, "z1": 1.35, "yfrac": 0.3},
    ],
    "overlays": [
        (0.0, 6.8, [("t", "DEADLY COIN?", (M, TOP), 72, YELLOW)]),
        (6.8, T_C, [("t", "PHYSICS SAYS: OUCH.", (M, TOP), 56, RED)]),
        (11.37, T_D, [("t", "NO AIR: 311 km/h", (M, TOP), 62, RED), ("a", 610, 320, 760, RED)]),
        (14.97, T_D, [("t", "= RACE CAR", (M, TOP + 85), 48, WHITE)]),
        (16.05, T_E, [("t", "AIR PUSHES BACK", (M, TOP), 62, CYAN), ("a", 470, 520, 340, CYAN), ("a", 640, 520, 340, CYAN)]),
        (22.86, T_E, [("t", "MAX ≈ 40 km/h", (M, TOP + 85), 52, YELLOW)]),
        (26.38, 29.1, [("t", "≈ FINGER FLICK", (M, TOP), 64, YELLOW)]),
        (29.1, T_F, [("t", "IT STINGS. THAT'S ALL.", (M, TOP), 50, CYAN)]),
        (31.68, 35.08, [("t", "REAL DANGER:", (M, TOP), 64, RED), ("t", "HEAVY + POINTY", (M, TOP + 85), 52, WHITE)]),
        (35.08, 37.37, [("t", "DON'T THROW STUFF", (M, TOP), 60, YELLOW), ("t", "OFF BUILDINGS", (M, TOP + 85), 48, WHITE)]),
        (37.37, None, [("t", "FOLLOW", (M, TOP), 80, YELLOW), ("t", "for everyday physics", (M, TOP + 80), 42, WHITE)]),
    ],
    "captions": [
        (0.0, 2.68, "This coin just fell from the top of the {Y}Empire State Building{W}."),
        (3.30, 4.36, "{Y}380 meters{W}."),
        (4.92, 6.09, "Can it {R}kill{W} someone below?"),
        (6.80, 7.87, "Everyone says yes."),
        (8.36, 10.78, "Physics says... {R}ouch{W}, at most."),
        (11.37, 14.56, "With no air, it would hit at {R}310 km/h{W}."),
        (14.97, 15.79, "Race car speed."),
        (16.05, 17.13, "But {C}air pushes back{W}."),
        (17.72, 22.28, "A light, flat coin tumbles, and drag stops it speeding up after just a few floors."),
        (22.86, 25.08, "Top speed? About {Y}40 km/h{W}."),
        (25.42, 25.75, "That's it."),
        (26.38, 28.45, "It hits with less energy than a {Y}flick of your finger{W}."),
        (29.10, 30.98, "It stings. That's all."),
        (31.68, 34.61, "The real danger? {R}Heavy, pointy things{W}."),
        (35.08, 36.96, "So {Y}don't throw anything{W} off buildings."),
        (37.37, None, "Follow for more everyday physics."),
    ],
    "sfx": [
        # air whistle while the coin falls
        "anoisesrc=c=white:a=0.4:d=3.0,bandpass=f=2400:w=900,afade=in:d=0.2,afade=out:st=2.4:d=0.6,volume=0.35",
        # tink: coin lands on the model
        "sine=f=3200:d=0.3,afade=out:d=0.3,adelay=3600|3600,volume=0.45",
        # bonk on Prof Pixel's head, then coin hits the ground
        "sine=f=420:d=0.18,afade=out:d=0.18,adelay=25900|25900,volume=0.7",
        "sine=f=3000:d=0.25,afade=out:d=0.25,adelay=26600|26600,volume=0.4",
    ],
})
