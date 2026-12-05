#!/usr/bin/env python3
"""Lint script/caption text for AI tells and channel rules. Stdlib only.
usage: slop_lint.py FILE [FILE...]   (exit 1 if findings)"""
import re, sys

SLOP = ("delve leverage robust seamless seamlessly crucial testament tapestry realm unlock unleash elevate "
    "embark journey game-changer groundbreaking revolutionize cutting-edge intricate multifaceted pivotal "
    "paramount myriad plethora moreover furthermore additionally utilize harness foster showcase underscore "
    "vibrant beacon").split() + [
    "in today's fast-paced world", "let's dive", "dive into", "dive deep", "buckle up", "stop scrolling",
    "you won't believe", "mind-blowing", "mind blowing", "shocking truth", "here's the thing",
    "at the end of the day", "it's important to note", "imagine a world", "follow for more",
    "tag someone who needs this", "the algorithm", "run don't walk", "secret sauce", "no one talks about"]
ONOMA = r"\b(w+u+b+|boo+m+|whoo*sh|swoo*sh|zoo+m|ka-?boom|bzz+t?|beep boop|ding|pop|splat|thud|whack|vroom|zap)\b"
METRIC = r"\b(\d[\d,.]*\s*(km/h|kph|km|kg|cm|mm|m/s|°C|celsius|liters?|litres?|grams?|meters?|metres?|kilometers?|kilograms?)|km/h|kph)\b"
IMPERIAL = r"\b(mph|miles?|ft|feet|foot|inch(es)?|\d\s*in\b|lbs?|pounds?|oz|ounces?|°F|fahrenheit|gallons?|yards?)\b"
STAY = r"(stay|stick|watch|wait)\s+(till|until|to|for)\s+the\s+(end|last)|till the end|until the end|wait for it"
TELLS = [
    (r"—|(?<![\d |])–(?![\d |])| – (?!\|)", "em/en dash"),
    (r"\bnot (just|only)\b.{0,50}\bbut\b|\bit'?s not .{0,40}, it'?s\b", "'not just X, it's Y' pattern"),
    (r"\.\.\.|…", "ellipsis (never in VO)"),
    (r"\bin conclusion\b|\bin summary\b", "essay closer"),
]

def main():
    bad = 0
    for path in sys.argv[1:]:
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            low = line.lower()
            def hit(rule, text):
                nonlocal bad
                bad += 1
                print(f"{path}:{n}: {rule}: {text.strip()[:70]}")
            for w in SLOP:
                if re.search(r"(?<!\w)" + re.escape(w.lower()) + r"(?!\w)", low): hit("slop", w)
            for pat, name in TELLS:
                if re.search(pat, low): hit("ai-tell", name)
            for m in re.finditer(ONOMA, low): hit("onomatopoeia (use real SFX)", m.group(0))
            if re.search(STAY, low): hit("empty promise", "stay till the end")
            m = re.search(METRIC, low)
            if m and not re.search(IMPERIAL, line, re.I): hit("metric without imperial", m.group(0))
    print(f"\n{bad} finding(s)")
    sys.exit(1 if bad else 0)

main()
