"""Make a 1080x1920 cover for Shorts/Reels. Headline sits inside the 4:5 grid-safe area (y 285-1635).

python3 cover.py <image> <out.png> "LINE 1" "LINE 2" [accent=yellow|red|cyan]
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1080, 1920
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
COL = {"yellow": (255, 205, 40), "red": (255, 80, 70), "cyan": (60, 240, 255)}


def fit(draw, text, maxw, size):
    while size > 40:
        f = ImageFont.truetype(FONT, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(FONT, size)


def make(src, out, l1, l2, accent="yellow"):
    acc = COL[accent]
    im = Image.open(src).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.08)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))

    # darken top band so text pops
    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for yy in range(0, 900):
        sd.line([(0, yy), (W, yy)], fill=int(170 * max(0, 1 - max(0, yy - 300) / 600)))
    im = Image.composite(Image.new("RGB", (W, H), (5, 10, 25)), im, shade)

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sharp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd, d = ImageDraw.Draw(glow), ImageDraw.Draw(sharp)
    f1 = fit(d, l1, W - 120, 150)
    f2 = fit(d, l2, W - 140, 96)
    y1, y2 = 430, 430 + f1.size // 2 + f2.size // 2 + 40
    gd.text((W // 2, y1), l1, font=f1, fill=acc + (255,), anchor="mm", stroke_width=10, stroke_fill=acc + (255,))
    d.text((W // 2, y1), l1, font=f1, fill=(255, 255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(10, 15, 30, 255))
    d.text((W // 2, y2), l2, font=f2, fill=acc + (255,), anchor="mm", stroke_width=6, stroke_fill=(10, 15, 30, 255))
    # brand tag
    ft = ImageFont.truetype(FONT, 40)
    tag = "PROF PIXEL · EVERYDAY PHYSICS"
    tw = d.textlength(tag, font=ft)
    d.rounded_rectangle([(W - tw) / 2 - 28, 1540, (W + tw) / 2 + 28, 1610], 34, fill=(10, 15, 30, 200))
    d.text((W // 2, 1575), tag, font=ft, fill=(255, 255, 255, 255), anchor="mm")
    g = glow.filter(ImageFilter.GaussianBlur(18))
    base = im.convert("RGBA")
    base = Image.alpha_composite(Image.alpha_composite(base, g), g)
    Image.alpha_composite(base, sharp).convert("RGB").save(out, quality=95)
    print("saved", out)


if __name__ == "__main__":
    make(*sys.argv[1:])
