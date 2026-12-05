#!/usr/bin/env python3
"""Pacing check: words json [{w,s,e}] + beat times. Stdlib only.
usage: beatcheck.py WORDS.json (--beats 0,3.5,6 | --beats-file B.json) [--loops "15:label,28:label"]
       [--max-gap 4] [--loop-window 12]
beats file: {"beats":[0,3.5,...],"loops":[{"t":15,"label":"..."}]}"""
import argparse, json, sys

def main():
    a = argparse.ArgumentParser()
    a.add_argument("words")
    a.add_argument("--beats")
    a.add_argument("--beats-file")
    a.add_argument("--loops", default="")
    a.add_argument("--max-gap", type=float, default=4.0)
    a.add_argument("--loop-window", type=float, default=12.0)
    a = a.parse_args()
    words = json.load(open(a.words))
    beats, loops = [], []
    if a.beats_file:
        d = json.load(open(a.beats_file))
        beats = d["beats"] if isinstance(d, dict) else d
        loops = d.get("loops", []) if isinstance(d, dict) else []
    if a.beats:
        beats = [float(x) for x in a.beats.split(",") if x.strip()]
    for item in filter(None, a.loops.split(",")):
        t, _, lab = item.partition(":")
        loops.append({"t": float(t), "label": lab})
    if not beats:
        sys.exit("no beats given")
    beats = sorted(beats)
    end = max(w["e"] for w in words)
    flags = 0

    fw = words[0]["s"]
    ok = fw <= 0.5
    flags += not ok
    print(f"first word: {fw:.2f}s ({words[0]['w']}) {'OK' if ok else 'FLAG >0.5s'}")
    print(f"duration: {end:.1f}s, {len(words)} words, {len(words)/end:.2f} w/s avg")

    bounds = beats + [end]
    print(f"\nbeat  start-end      gap   words  w/s")
    worst = (0, 0)
    for i, b in enumerate(beats):
        e = bounds[i + 1]
        n = sum(1 for w in words if b <= w["s"] < e)
        dur = e - b
        wps = n / dur if dur else 0
        f = []
        if dur > a.max_gap: f.append(f"GAP>{a.max_gap:g}s")
        if wps > 3.4: f.append("dense")
        if n and wps < 1.2: f.append("slow")
        flags += bool(f)
        if dur > worst[0]: worst = (dur, b)
        print(f"{i+1:>3}  {b:6.1f}-{e:6.1f}  {dur:5.1f}  {n:4d}  {wps:4.1f}  {' '.join(f)}")
    print(f"longest no-new-beat gap: {worst[0]:.1f}s from {worst[1]:.1f}s")

    if loops:
        print("\nopen loops:")
        for lp in loops:
            t = lp["t"]
            # loop line ends at first sentence-end word at/after t
            se = next((w["e"] for w in words if w["e"] >= t and w["w"][-1:] in ".?!"), t)
            nxt = next((b for b in beats if b > se), None)
            paid = nxt is not None and nxt - t <= a.loop_window
            flags += not paid
            when = f"next beat {nxt:.1f}s (+{nxt-t:.1f}s)" if nxt else "no later beat"
            print(f"  t={t:g} '{lp.get('label','')}': line ends {se:.1f}s, {when} {'OK' if paid else 'FLAG > '+str(a.loop_window)+'s'}")
        print("  (beat timing only; confirm the payoff content really answers the loop)")
    print(f"\nflags: {flags}")

main()
