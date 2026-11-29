#!/usr/bin/env python3
"""Assemble video #001 (falling elevator) from generated assets.

Usage: python3 edit.py  -> writes out/final.mp4
Requires ffmpeg + Pillow. Everything here is free (no generation credits).
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "tmp")
os.makedirs(TMP, exist_ok=True)
W, H, FPS = 720, 1280, 30
BRAND = os.path.join(HERE, "..", "..", "brand", "prof-pixel-brick.png")
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
CYAN, YELLOW, RED, WHITE = (60, 240, 255), (255, 205, 40), (255, 80, 70), (255, 255, 255)


def sh(cmd):
    subprocess.run(cmd, shell=True, check=True)


def dur(path):
    return float(subprocess.check_output(
        f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{path}"', shell=True))


ENC = f"-r {FPS} -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -an"


# ---------- segments ----------
def still_zoom(img, length, out, z0=1.0, z1=1.12, yfrac=0.5):
    n = int(round(length * FPS))
    sh(f'ffmpeg -v error -y -loop 1 -i "{img}" -vf "scale={W*4}:{H*4}:force_original_aspect_ratio=increase,'
       f'crop={W*4}:{H*4},zoompan=z=\'{z0}+({z1}-{z0})*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'(ih-ih/zoom)*{yfrac}\':'
       f'd={n}:s={W}x{H}:fps={FPS}" -frames:v {n} {ENC} "{out}"')


def video_fit(src, length, out, speed=1.0, src_len=None):
    trim = f"-t {src_len} " if src_len else ""
    sh(f'ffmpeg -v error -y {trim}-i "{src}" -vf "setpts={1/speed}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,'
       f'crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=10" -t {length} {ENC} "{out}"')


clip1 = os.path.join(A, "clip1-hook.mp4")
clip5 = os.path.join(A, "clip5-weightless.mp4")
c1 = dur(clip1)
C5_LEN = 4.2  # clip5 ends with him landing on the floor; keep only the floating part
sh(f'ffmpeg -v error -y -sseof -0.05 -i "{clip1}" -frames:v 1 "{TMP}/c1_last.png"')
sh(f'ffmpeg -v error -y -ss 3.3 -i "{clip1}" -frames:v 1 "{TMP}/c1_shaft.png"')

# timeline cut points (seconds) — matched to vo-archie-tight.mp3 pauses
T_B, T_C, T_D, T_E, T_F, T_END = c1, 10.85, 15.9, 25.0, 34.3, dur(os.path.join(A, "vo-archie-tight.mp3")) + 0.6
segs = [
    ("A", lambda o: video_fit(clip1, T_B, o)),
    ("B", lambda o: still_zoom(f"{TMP}/c1_last.png", T_C - T_B, o, 1.0, 1.18)),
    ("C", lambda o: still_zoom(f"{TMP}/c1_shaft.png", T_D - T_C, o, 1.0, 1.15)),
    ("D", lambda o: still_zoom(os.path.join(A, "still-jump.png"), T_E - T_D, o, 1.05, 1.0)),
    ("E", lambda o: video_fit(clip5, T_F - T_E, o, speed=C5_LEN / (T_F - T_E), src_len=C5_LEN)),
    ("F", lambda o: still_zoom(BRAND, T_END - T_F, o, 1.25, 1.35, yfrac=0.3)),
]
with open(f"{TMP}/list.txt", "w") as f:
    for name, fn in segs:
        p = f"{TMP}/seg_{name}.mp4"
        fn(p)
        f.write(f"file '{p}'\n")
sh(f'ffmpeg -v error -y -f concat -safe 0 -i "{TMP}/list.txt" -c copy "{TMP}/base.mp4"')


# ---------- neon overlays ----------
def font(size):
    return ImageFont.truetype(FONT, size)


def neon_text(draw_layers, text, xy, size, color, anchor="mm"):
    glow, sharp = draw_layers
    f = font(size)
    glow.text(xy, text, font=f, fill=color + (255,), anchor=anchor, stroke_width=6, stroke_fill=color + (255,))
    sharp.text(xy, text, font=f, fill=WHITE + (255,), anchor=anchor, stroke_width=3, stroke_fill=(10, 20, 40, 255))


def arrow(draw_layers, x, y0, y1, color, width=18):
    glow, sharp = draw_layers
    head = 46 if abs(y1 - y0) > 120 else 30
    d = 1 if y1 > y0 else -1
    for L, w in ((glow, width + 10), (sharp, width)):
        L.line([(x, y0), (x, y1 - d * head)], fill=color + (255,), width=w)
        L.polygon([(x - head, y1 - d * head), (x + head, y1 - d * head), (x, y1)], fill=color + (255,))


def make_overlay(name, items):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sharp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layers = (ImageDraw.Draw(glow), ImageDraw.Draw(sharp))
    for it in items:
        if it[0] == "t":
            neon_text(layers, *it[1:])
        else:
            arrow(layers, *it[1:])
    g = glow.filter(ImageFilter.GaussianBlur(14))
    out = Image.alpha_composite(Image.alpha_composite(Image.new("RGBA", (W, H)), g), g)
    out = Image.alpha_composite(out, sharp)
    p = f"{TMP}/ov_{name}.png"
    out.save(p)
    return p


TOP = 170
overlays = [  # (start, end, items)
    (0.0, 6.2, [("t", "JUMP = SURVIVE?", (W // 2, TOP), 64, YELLOW)]),
    (6.2, T_C, [("t", "SPOILER: NO.", (W // 2, TOP), 72, RED)]),
    (T_C, T_D, [("t", "10 FLOORS ≈ 30 m", (W // 2, TOP), 60, CYAN)]),
    (12.9, T_D, [("a", 600, 330, 700, RED), ("t", "87 km/h", (560, 770), 64, RED)]),
    (T_D, T_E, [("a", 600, 300, 720, RED), ("t", "87", (600, 780), 60, RED)]),
    (17.4, T_E, [("a", 120, 720, 560, CYAN), ("t", "+3 m/s", (150, 800), 44, CYAN)]),
    (20.3, T_E, [("t", "87 → 76 km/h", (W // 2, TOP), 62, YELLOW)]),
    (22.2, T_E, [("t", "= 7.5 FLOORS", (W // 2, TOP + 80), 50, WHITE)]),
    (28.9, T_F, [("t", "WEIGHTLESS", (W // 2, TOP), 72, CYAN)]),
    (32.7, T_F, [("t", "NO FLOOR = NO JUMP", (W // 2, TOP + 85), 50, YELLOW)]),
    (35.5, 37.8, [("t", "LIE FLAT", (W // 2, TOP), 76, YELLOW)]),
    (37.8, 41.3, [("t", "SAFETY BRAKES", (W // 2, TOP), 64, CYAN), ("t", "= ALMOST IMPOSSIBLE", (W // 2, TOP + 80), 44, WHITE)]),
    (41.3, T_END, [("t", "FOLLOW", (W // 2, TOP), 80, YELLOW), ("t", "for everyday physics", (W // 2, TOP + 80), 42, WHITE)]),
]

# ---------- captions (ASS) ----------
caps = [
    (0.0, 2.47, "This elevator just dropped {Y}TEN FLOORS{W}."),
    (2.95, 5.64, "Everyone says: {Y}jump{W} at the last second."),
    (6.2, 7.85, "Spoiler: it {R}won't{W} save you."),
    (8.57, 10.26, "And the reason is {Y}crazier{W} than you think."),
    (10.85, 12.92, "Ten floors. By the bottom,"),
    (12.92, 15.35, "you're doing {R}87 km/h{W}."),
    (16.04, 19.7, "Your best jump? {C}3 m/s{W}."),
    (20.3, 21.71, "That leaves {Y}76{W}."),
    (22.17, 24.59, "Like falling 7 floors instead of 10."),
    (25.15, 28.28, "But here's the crazy part: you're falling {Y}with{W} the elevator."),
    (28.91, 29.79, "You're {C}weightless{W}."),
    (30.45, 32.11, "There's no floor to push against..."),
    (32.71, 33.7, "You {R}can't even jump{W}."),
    (34.41, 37.3, "Real tip: {Y}lie flat{W} to spread the impact."),
    (37.84, 40.7, "Good news: safety brakes make this almost impossible."),
    (41.4, T_END, "Follow for more everyday physics."),
]


def ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


col = {"Y": r"{\c&H28CDFF&}", "R": r"{\c&H4650FF&}", "C": r"{\c&HFFF03C&}", "W": r"{\c&HFFFFFF&}"}
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter ExtraBold,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,60,60,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for s, e, txt in caps:
    for k, v in col.items():
        txt = txt.replace("{" + k + "}", v)
    ass += f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\fad(60,60)}}{txt}\n"
with open(f"{TMP}/caps.ass", "w") as f:
    f.write(ass)

# ---------- composite video ----------
inputs, chain, last = "", [], "0:v"
for i, (s, e, items) in enumerate(overlays):
    p = make_overlay(str(i), items)
    inputs += f' -loop 1 -t {T_END} -i "{p}"'
    nxt = f"v{i}"
    chain.append(f"[{i+1}:v]format=rgba,fade=in:st={s}:d=0.15:alpha=1[o{i}];"
                 f"[{last}][o{i}]overlay=0:0:enable='between(t,{s},{e})'[{nxt}]")
    last = nxt
chain.append(f"[{last}]ass={TMP}/caps.ass[vout]")
with open(f"{TMP}/fc.txt", "w") as f:
    f.write(";".join(chain))
sh(f'ffmpeg -v error -y -i "{TMP}/base.mp4"{inputs} -filter_complex_script "{TMP}/fc.txt" '
   f'-map "[vout]" -t {T_END} {ENC} "{TMP}/video.mp4"')

# ---------- audio: VO + synthesized SFX ----------
pops = [s for s, _, _ in overlays if s > 0.5]
sfx = [
    # falling rumble/whoosh 0-4.4 s
    f"anoisesrc=c=brown:a=0.6:d=4.4,highpass=f=80,lowpass=f=900,afade=in:d=0.3,afade=out:st=3.6:d=0.8,volume=0.55[s0]",
    # electric zap
    f"anoisesrc=c=white:a=0.5:d=0.35,highpass=f=2500,afade=out:st=0.05:d=0.3,adelay=300|300,volume=0.5[s1]",
    # model lands: thud
    f"sine=f=70:d=0.35,afade=out:d=0.35,adelay=4600|4600,volume=0.9[s2]",
    # airy float under weightless scene
    f"anoisesrc=c=pink:a=0.25:d={T_F - T_E},bandpass=f=1800:w=1200,afade=in:d=1,afade=out:st={T_F - T_E - 1}:d=1,"
    f"adelay={int(T_E*1000)}|{int(T_E*1000)},volume=0.35[s3]",
]
for i, s in enumerate(pops):
    sfx.append(f"sine=f=1100:d=0.07,afade=out:d=0.07,adelay={int(s*1000)}|{int(s*1000)},volume=0.25[p{i}]")
labels = "".join(f"[s{i}]" for i in range(4)) + "".join(f"[p{i}]" for i in range(len(pops)))
n = 4 + len(pops)
afc = ";".join(sfx) + f";{labels}amix=inputs={n}:normalize=0[sfx];" \
      f"[1:a]aformat=channel_layouts=stereo,volume=1.0[vo];[sfx]aformat=channel_layouts=stereo[sf];" \
      f"[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]"
with open(f"{TMP}/afc.txt", "w") as f:
    f.write(afc)
sh(f'ffmpeg -v error -y -i "{TMP}/video.mp4" -i "{A}/vo-archie-tight.mp3" -filter_complex_script "{TMP}/afc.txt" '
   f'-map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -t {T_END} -movflags +faststart "{OUT}/final.mp4"')
print("done ->", os.path.join(OUT, "final.mp4"), round(T_END, 2), "s")
