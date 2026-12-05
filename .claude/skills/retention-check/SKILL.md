---
name: retention-check
description: Pre-render pacing check of a Prof Pixel script against word timings (first word, beat gaps, words/s, open loops). Use after VO transcription, before render.
---
# retention-check

Run after the VO is transcribed (Higgsfield VO -> words json), before render.

```
python3 tools/beatcheck.py videos/NNN-name/assets/words-full.json --beats 0,3.5,6,12,15.2,23 --loops "15.2:Paid? ,28:..." 
python3 tools/beatcheck.py WORDS.json --beats-file beats.json [--max-gap 4] [--loop-window 12]
```
- words json: list of `{w, s, e}` (seconds).
- beats: times of a new visual/camera event (from the Camera Plan table). Beats file: `{"beats":[0,3.5,...], "loops":[{"t":15,"label":"not the weird part"}]}`.
- Report: first word time (want <= 0.5 s), longest gap with no new beat (> 4 s flagged), words/s per beat (flag > 3.4 or < 1.2), each open loop and when it is paid (next beat/sentence end within N s).

Fix order: add a visual change in a flagged gap (camera move, object change, tag), split dense beats, move a loop earlier. Check quality of beats, not just timing: every beat must show something new. Also confirm the transcript matches script.md (TTS repeats/invents words). Gaps are a heuristic; retention is judged by real data in `perf-review`.

IG safe zone (adapted from instagram-agent-skill): keep key text/subject above y=1440 of 1920 and 230 px clear on the right. Check preview frames.
