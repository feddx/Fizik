"""Reusable editor for Prof Pixel shorts (9:16, brick stop-motion).

A video folder provides a config dict and calls render(cfg). Free: ffmpeg + Pillow only.

cfg keys:
  dir        video folder (assets/ inside, out/ is created)
  vo         VO mp3 path (already tightened)
  segments   list of dicts, back to back from t=0:
               {"video": path, "src_len": opt, "speed": "fit"|float}
               {"still": path, "z0":1.0, "z1":1.12, "yfrac":0.5}
             each with "end": absolute end time (last one may use "end": None -> VO end + tail)
  overlays   list of (start, end|None, items); items: ("t", text, (x,y), size, color) | ("a", x, y0, y1, color)
  captions   list of (start, end|None, text) with {Y}{R}{C}{W} color tags
  sfx        list of ffmpeg lavfi source chains (without output label); "pop" blips are added per overlay
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 720, 1280, 30
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
CYAN, YELLOW, RED, WHITE = (60, 240, 255), (255, 205, 40), (255, 80, 70), (255, 255, 255)
TOP = 170
ENC = f"-r {FPS} -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -an"
BRAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand", "prof-pixel-brick.png")


def sh(cmd):
    subprocess.run(cmd, shell=True, check=True)


def dur(path):
    return float(subprocess.check_output(
        f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{path}"', shell=True))


def frame(src, t, out):
    arg = f"-sseof -0.05" if t == "last" else f"-ss {t}"
    sh(f'ffmpeg -v error -y {arg} -i "{src}" -frames:v 1 "{out}"')
    return out


def still_zoom(img, length, out, z0=1.0, z1=1.12, yfrac=0.5):
    n = int(round(length * FPS))
    sh(f'ffmpeg -v error -y -loop 1 -i "{img}" -vf "scale={W*4}:{H*4}:force_original_aspect_ratio=increase,'
       f'crop={W*4}:{H*4},zoompan=z=\'{z0}+({z1}-{z0})*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'(ih-ih/zoom)*{yfrac}\':'
       f'd={n}:s={W}x{H}:fps={FPS}" -frames:v {n} {ENC} "{out}"')


def video_fit(src, length, out, speed=1.0, src_len=None):
    trim = f"-t {src_len} " if src_len else ""
    sh(f'ffmpeg -v error -y {trim}-i "{src}" -vf "setpts={1/speed}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,'
       f'crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=15" -t {length} {ENC} "{out}"')


def _overlay_png(path, items):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sharp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd, sd = ImageDraw.Draw(glow), ImageDraw.Draw(sharp)
    for it in items:
        if it[0] == "t":
            _, text, xy, size, color = it
            f = ImageFont.truetype(FONT, size)
            gd.text(xy, text, font=f, fill=color + (255,), anchor="mm", stroke_width=6, stroke_fill=color + (255,))
            sd.text(xy, text, font=f, fill=WHITE + (255,), anchor="mm", stroke_width=3, stroke_fill=(10, 20, 40, 255))
        else:
            _, x, y0, y1, color = it
            head = 46 if abs(y1 - y0) > 120 else 30
            d = 1 if y1 > y0 else -1
            for L, w in ((gd, 28), (sd, 18)):
                L.line([(x, y0), (x, y1 - d * head)], fill=color + (255,), width=w)
                L.polygon([(x - head, y1 - d * head), (x + head, y1 - d * head), (x, y1)], fill=color + (255,))
    g = glow.filter(ImageFilter.GaussianBlur(14))
    out = Image.alpha_composite(Image.alpha_composite(Image.new("RGBA", (W, H)), g), g)
    Image.alpha_composite(out, sharp).save(path)


def _ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def render(cfg):
    d = cfg["dir"]
    out_dir = os.path.join(d, "out")
    tmp = os.path.join(out_dir, "tmp")
    os.makedirs(tmp, exist_ok=True)
    end = dur(cfg["vo"]) + cfg.get("tail", 0.6)
    fix = lambda t: end if t is None else t

    # segments
    start = 0.0
    with open(f"{tmp}/list.txt", "w") as f:
        for i, s in enumerate(cfg["segments"]):
            e = fix(s["end"])
            length = e - start
            p = f"{tmp}/seg_{i}.mp4"
            if "video" in s:
                src_len = s.get("src_len") or dur(s["video"])
                speed = src_len / length if s.get("speed") == "fit" else s.get("speed", 1.0)
                video_fit(s["video"], length, p, speed, s.get("src_len"))
            else:
                still_zoom(s["still"], length, p, s.get("z0", 1.0), s.get("z1", 1.12), s.get("yfrac", 0.5))
            f.write(f"file '{p}'\n")
            start = e
    sh(f'ffmpeg -v error -y -f concat -safe 0 -i "{tmp}/list.txt" -c copy "{tmp}/base.mp4"')

    # captions
    col = {"Y": r"{\c&H28CDFF&}", "R": r"{\c&H4650FF&}", "C": r"{\c&HFFF03C&}", "W": r"{\c&HFFFFFF&}"}
    ass = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\n\n[V4+ Styles]\n"
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           "Style: Cap,Inter ExtraBold,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,60,60,300,1\n\n"
           "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    for s, e, txt in cfg["captions"]:
        for k, v in col.items():
            txt = txt.replace("{" + k + "}", v)
        ass += f"Dialogue: 0,{_ts(s)},{_ts(fix(e))},Cap,,0,0,0,,{{\\fad(60,60)}}{txt}\n"
    open(f"{tmp}/caps.ass", "w").write(ass)

    # overlays + captions
    inputs, chain, last = "", [], "0:v"
    for i, (s, e, items) in enumerate(cfg["overlays"]):
        p = f"{tmp}/ov_{i}.png"
        _overlay_png(p, items)
        inputs += f' -loop 1 -t {end} -i "{p}"'
        chain.append(f"[{i+1}:v]format=rgba,fade=in:st={s}:d=0.15:alpha=1[o{i}];"
                     f"[{last}][o{i}]overlay=0:0:enable='between(t,{s},{fix(e)})'[v{i}]")
        last = f"v{i}"
    chain.append(f"[{last}]ass={tmp}/caps.ass[vout]")
    open(f"{tmp}/fc.txt", "w").write(";".join(chain))
    sh(f'ffmpeg -v error -y -i "{tmp}/base.mp4"{inputs} -filter_complex_script "{tmp}/fc.txt" '
       f'-map "[vout]" -t {end} {ENC} "{tmp}/video.mp4"')

    # audio
    sfx = list(cfg.get("sfx", []))
    for s, _, _ in cfg["overlays"]:
        if s > 0.5:
            ms = int(s * 1000)
            sfx.append(f"sine=f=1100:d=0.07,afade=out:d=0.07,adelay={ms}|{ms},volume=0.25")
    labels = "".join(f"[s{i}]" for i in range(len(sfx)))
    afc = ";".join(f"{c}[s{i}]" for i, c in enumerate(sfx))
    afc += (f";{labels}amix=inputs={len(sfx)}:normalize=0,aformat=channel_layouts=stereo[sf];"
            f"[1:a]aformat=channel_layouts=stereo[vo];[vo][sf]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]")
    open(f"{tmp}/afc.txt", "w").write(afc)
    final = os.path.join(out_dir, "final.mp4")
    sh(f'ffmpeg -v error -y -i "{tmp}/video.mp4" -i "{cfg["vo"]}" -filter_complex_script "{tmp}/afc.txt" '
       f'-map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -t {end} -movflags +faststart "{final}"')
    print("done ->", final, round(end, 2), "s")
    return final
